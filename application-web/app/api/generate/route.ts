import Anthropic from "@anthropic-ai/sdk";
import { buildMeta, type Choice } from "@/lib/catalog";
import { FORMAT, niveauTxt, rules } from "@/lib/prompt";
import { chooseModel, costUsd, type Kind } from "@/lib/models";
import { GenError, generateEval } from "@/lib/claude";
import { isAllowed, supabaseServer } from "@/lib/supabase/server";
import type { Meta, Niveau, Qualite } from "@/lib/types";

export const maxDuration = 300;
export const runtime = "nodejs";

const MEDIA = new Set(["image/jpeg", "image/png", "image/webp"]);
const client = new Anthropic();

type Body =
  | { mode: "new"; choice: Choice; titre?: string; consignes?: string; images?: { media_type: string; data: string }[] }
  | { mode: "rework"; id: string; instr: string; niveau?: Niveau | null; asNew?: boolean; qualite?: Qualite | null };

const fail = (msg: string, status = 400) => Response.json({ error: msg }, { status });

export async function POST(req: Request) {
  const supabase = await supabaseServer();
  const { data: auth } = await supabase.auth.getUser();
  const user = auth.user;
  if (!user) return fail("non connecté", 401);
  if (!isAllowed(user.email)) return fail("accès non autorisé", 403);

  const perHour = Number(process.env.MAX_GENERATIONS_PER_HOUR ?? 15);
  const { count } = await supabase
    .from("generations")
    .select("id", { count: "exact", head: true })
    .gte("created_at", new Date(Date.now() - 3600_000).toISOString());
  if ((count ?? 0) >= perHour) return fail("Limite horaire atteinte : réessaie un peu plus tard.", 429);

  let body: Body;
  try {
    body = await req.json();
  } catch {
    return fail("requête invalide");
  }

  let meta: Meta;
  let userContent: Anthropic.Beta.BetaContentBlockParam[];
  let targetId: string | null = null;
  let kind: Kind = "new";

  if (body.mode === "new") {
    const imgs = body.images ?? [];
    if (imgs.length > 8) return fail("8 photos au maximum");
    if (imgs.some((i) => !MEDIA.has(i.media_type) || typeof i.data !== "string")) return fail("format de photo non accepté");
    if (imgs.reduce((s, i) => s + i.data.length, 0) > 4_300_000) return fail("photos trop lourdes");
    const consignes = (body.consignes ?? "").slice(0, 2000).trim();
    const titre = (body.titre ?? "").slice(0, 200).trim();
    if (!imgs.length && !consignes) return fail("ajoute une photo ou des consignes");
    meta = buildMeta(body.choice);
    const text = [
      rules(meta),
      niveauTxt(meta.niveau),
      titre && `Leçon : ${titre}.`,
      imgs.length && "Les photos jointes montrent la leçon (cahier, manuel, fiches).",
      consignes && `Consignes de l’enseignant(e) : ${consignes}`,
      FORMAT,
    ].filter(Boolean).join("\n");
    userContent = [
      ...imgs.map((i) => ({
        type: "image" as const,
        source: { type: "base64" as const, media_type: i.media_type as "image/jpeg", data: i.data },
      })),
      { type: "text", text },
    ];
  } else if (body.mode === "rework") {
    const { data: row } = await supabase.from("evaluations").select("id, meta, data").eq("id", body.id).single();
    if (!row) return fail("évaluation introuvable", 404);
    meta = { ...(row.meta as Meta), ...(body.niveau ? { niveau: body.niveau } : {}) };
    if (body.qualite === "auto" || body.qualite === "standard" || body.qualite === "superieure") meta.qualite = body.qualite;
    kind = body.asNew ? "variant" : "modif";
    const instr = String(body.instr ?? "").slice(0, 1000);
    if (!body.asNew) targetId = row.id;
    userContent = [{
      type: "text",
      text: `${rules(meta)}
Voici une évaluation déjà préparée, au format JSON :
${JSON.stringify(row.data)}
DEMANDE DE L’ENSEIGNANT(E) : ${instr}
Garde la même leçon, la même langue et le même format. Sauf demande contraire, le total reste 20 points. Réponds avec l’évaluation complète.
${FORMAT}`,
    }];
  } else return fail("mode inconnu");

  const enc = new TextEncoder();
  const stream = new ReadableStream({
    async start(ctl) {
      const send = (o: object) => ctl.enqueue(enc.encode(JSON.stringify(o) + "\n"));
      try {
        const pick = chooseModel(meta, kind, meta.qualite ?? "auto");
        send({ t: "model", model: pick.model });
        const { ev, model, input, output } = await generateEval(client, userContent, (n) => send({ t: "progress", n }), pick);
        meta.modele = model;
        const row = { titre: ev.titre || "Évaluation", matiere: ev.matiere || meta.subj, meta, data: ev, updated_at: new Date().toISOString() };
        const saved = targetId
          ? await supabase.from("evaluations").update(row).eq("id", targetId).select("id, titre, matiere, meta, data, created_at").single()
          : await supabase.from("evaluations").insert({ ...row, user_id: user.id }).select("id, titre, matiere, meta, data, created_at").single();
        if (saved.error) throw saved.error;

        await supabase.from("generations").insert({
          user_id: user.id,
          evaluation_id: saved.data.id,
          kind,
          model,
          input_tokens: input,
          output_tokens: output,
          cost_usd: costUsd(model, input, output),
        });
        send({ t: "done", row: saved.data });
      } catch (e) {
        console.error(e);
        const msg = e instanceof GenError ? e.message
          : e instanceof Anthropic.RateLimitError ? "Claude est très demandé : réessaie dans une minute."
          : e instanceof Anthropic.APIError ? "Erreur du service Claude. Réessaie."
          : "Une erreur est survenue. Réessaie.";
        send({ t: "error", msg });
      }
      ctl.close();
    },
  });
  return new Response(stream, { headers: { "Content-Type": "application/x-ndjson; charset=utf-8", "Cache-Control": "no-store" } });
}
