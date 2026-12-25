"use client";
import { useEffect, useRef, useState } from "react";
import { CLASSES, DEF_CLS, SECTIONS, SUBJ, t, type Choice } from "@/lib/catalog";
import { dirOf, langOf, sheetHtml, total } from "@/lib/sheet";
import { supabaseBrowser } from "@/lib/supabase/client";
import type { EvalRow, Lang, Niveau, Qualite, Sys, Ui } from "@/lib/types";

interface Photo { blob: Blob; url: string }

async function shrink(file: File): Promise<Blob> {
  const bmp = await createImageBitmap(file);
  const k = Math.min(1, 1500 / Math.max(bmp.width, bmp.height));
  const c = document.createElement("canvas");
  c.width = Math.round(bmp.width * k);
  c.height = Math.round(bmp.height * k);
  c.getContext("2d")!.drawImage(bmp, 0, 0, c.width, c.height);
  return new Promise((r, j) => c.toBlob((b) => (b ? r(b) : j(new Error("toBlob"))), "image/jpeg", 0.82));
}
const toB64 = (b: Blob) =>
  new Promise<string>((r) => {
    const fr = new FileReader();
    fr.onload = () => r(String(fr.result).split(",")[1]);
    fr.readAsDataURL(b);
  });

type Status = { text: string; err?: boolean } | null;
const modelName = (m?: string) => (!m ? "" : m.includes("sonnet") ? "Sonnet" : m.includes("opus") ? "Opus" : m);

export default function Atelier({ ui, initial }: { ui: Ui; initial: EvalRow[] }) {
  const T = (k: string, n?: string | number) => t(ui, k, n);
  const [rows, setRows] = useState<EvalRow[]>(initial);
  const [photos, setPhotos] = useState<Photo[]>([]);
  const [choice, setChoice] = useState<Choice>({ sys: "tn", cls: DEF_CLS.tn, sec: 0, mat: 0, lng: "auto", niveau: "habituel", qualite: "auto" });
  const [titre, setTitre] = useState("");
  const [cons, setCons] = useState("");
  const [busy, setBusy] = useState(false);
  const [status, setStatus] = useState<Status>(null);
  const [vstatus, setVstatus] = useState<Status>(null);
  const [cur, setCur] = useState<EvalRow | null>(null);
  const [mode, setMode] = useState<"sujet" | "corrige">("sujet");
  const [mod, setMod] = useState("");
  const [delArm, setDelArm] = useState(false);
  const [over, setOver] = useState(false);
  const fileRef = useRef<HTMLInputElement>(null);
  const viewRef = useRef<HTMLElement>(null);

  useEffect(() => {
    try {
      const saved = JSON.parse(localStorage.getItem("atelier-choice") ?? "null");
      if (saved && (saved.sys === "tn" || saved.sys === "fr")) setChoice((c) => ({ ...c, ...saved }));
    } catch {}
  }, []);
  const upd = (p: Partial<Choice>) =>
    setChoice((c) => {
      const n = { ...c, ...p };
      try { localStorage.setItem("atelier-choice", JSON.stringify({ sys: n.sys, cls: n.cls, sec: n.sec, mat: n.mat, lng: n.lng, qualite: n.qualite })); } catch {}
      return n;
    });

  const addFiles = async (fs: File[]) => {
    const add: Photo[] = [];
    for (const f of fs) {
      if (!f.type.startsWith("image/")) continue;
      try { const b = await shrink(f); add.push({ blob: b, url: URL.createObjectURL(b) }); } catch {}
    }
    setPhotos((p) => {
      const all = [...p, ...add];
      if (all.length > 8) setStatus({ text: T("tooMany"), err: true });
      return all.slice(0, 8);
    });
  };

  const openRow = (r: EvalRow) => {
    setCur(r);
    setMode("sujet");
    const tot = total(r.data);
    setVstatus(Math.abs(tot - 20) > 0.01 ? { text: T("total", Math.round(tot * 100) / 100), err: true } : null);
    setTimeout(() => viewRef.current?.scrollIntoView({ behavior: "smooth", block: "start" }), 50);
  };

  async function run(body: object, set: (s: Status) => void, startText: string): Promise<EvalRow | null> {
    set({ text: startText });
    const res = await fetch("/api/generate", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });
    if (!res.ok || !res.body) {
      const j = await res.json().catch(() => ({}));
      set({ text: j.error || T("err"), err: true });
      return null;
    }
    const reader = res.body.getReader();
    const dec = new TextDecoder();
    let buf = "";
    for (;;) {
      const { value, done } = await reader.read();
      if (done) break;
      buf += dec.decode(value, { stream: true });
      let i;
      while ((i = buf.indexOf("\n")) >= 0) {
        const line = buf.slice(0, i);
        buf = buf.slice(i + 1);
        if (!line) continue;
        const m = JSON.parse(line);
        if (m.t === "model") set({ text: `${startText} (${modelName(m.model)})` });
        else if (m.t === "progress") set({ text: T("writing", m.n) });
        else if (m.t === "error") { set({ text: m.msg || T("err"), err: true }); return null; }
        else if (m.t === "done") return m.row as EvalRow;
      }
    }
    set({ text: T("err"), err: true });
    return null;
  }

  const go = async () => {
    if (busy) return;
    if (!photos.length && !cons.trim()) { setStatus({ text: T("needPhoto"), err: true }); return; }
    setBusy(true);
    try {
      const images = await Promise.all(photos.map(async (p) => ({ media_type: "image/jpeg", data: await toB64(p.blob) })));
      if (images.reduce((s, i) => s + i.data.length, 0) > 4_300_000) { setStatus({ text: T("tooBig"), err: true }); return; }
      const row = await run({ mode: "new", choice, titre, consignes: cons, images }, setStatus, T("reading"));
      if (row) {
        setStatus({ text: T("ready") });
        setRows((r) => [row, ...r]);
        photos.forEach((p) => URL.revokeObjectURL(p.url));
        setPhotos([]);
        openRow(row);
      }
    } catch {
      setStatus({ text: T("err"), err: true });
    } finally {
      setBusy(false);
    }
  };

  const rework = async (instr: string, niveau: Niveau | null, asNew: boolean) => {
    if (busy || !cur) return;
    setBusy(true);
    try {
      const row = await run({ mode: "rework", id: cur.id, instr, niveau, asNew }, setVstatus, T("newV"));
      if (row) {
        setRows((r) => (asNew ? [row, ...r] : r.map((x) => (x.id === row.id ? row : x))));
        openRow(row);
        setVstatus({ text: T("newReady") });
      }
    } catch {
      setVstatus({ text: T("err"), err: true });
    } finally {
      setBusy(false);
    }
  };

  const del = async () => {
    if (!cur) return;
    if (!delArm) { setDelArm(true); setTimeout(() => setDelArm(false), 4000); return; }
    setDelArm(false);
    const { error } = await supabaseBrowser().from("evaluations").delete().eq("id", cur.id);
    if (error) { setVstatus({ text: T("err"), err: true }); return; }
    setRows((r) => r.filter((x) => x.id !== cur.id));
    setCur(null);
  };

  const sys = choice.sys;
  const cl = CLASSES[sys][choice.cls];
  const lng = (l: Lang | "auto") => T(l === "fr" ? "frL" : l);

  return (
    <main>
      <section className="card" id="new">
        <h2>{T("newEval")}</h2>
        <div
          id="drop" tabIndex={0} role="button" aria-label={T("dropB")} className={over ? "over" : ""}
          onClick={() => fileRef.current?.click()}
          onKeyDown={(e) => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); fileRef.current?.click(); } }}
          onDragOver={(e) => { e.preventDefault(); setOver(true); }}
          onDragLeave={() => setOver(false)}
          onDrop={(e) => { e.preventDefault(); setOver(false); addFiles([...e.dataTransfer.files]); }}
        >
          <b>{T("dropB")}</b><br /><span>{T("dropS")}</span>
        </div>
        <input ref={fileRef} type="file" accept="image/*" multiple hidden onChange={(e) => { addFiles([...(e.target.files ?? [])]); e.target.value = ""; }} />
        <div id="thumbs">
          {photos.map((p, i) => (
            <figure key={p.url}>
              <img src={p.url} alt={String(i + 1)} />
              <button aria-label={`${T("remove")} ${i + 1}`} onClick={() => { URL.revokeObjectURL(p.url); setPhotos((ps) => ps.filter((_, j) => j !== i)); }}>✕</button>
            </figure>
          ))}
        </div>
        <div className="row">
          <div>
            <label htmlFor="sys">{T("sys")}</label>
            <select id="sys" value={sys} onChange={(e) => { const s = e.target.value as Sys; upd({ sys: s, cls: DEF_CLS[s], mat: 0 }); }}>
              <option value="tn">{T("tn")}</option><option value="fr">{T("fr")}</option>
            </select>
          </div>
          <div>
            <label htmlFor="cls">{T("cls")}</label>
            <select id="cls" value={choice.cls} onChange={(e) => upd({ cls: +e.target.value })}>
              {CLASSES[sys].map((c, i) => <option key={i} value={i}>{c[ui]}</option>)}
            </select>
          </div>
          {cl?.sec && (
            <div>
              <label htmlFor="sec">{T("sec")}</label>
              <select id="sec" value={choice.sec} onChange={(e) => upd({ sec: +e.target.value })}>
                {SECTIONS.map((s, i) => <option key={i} value={i}>{ui === "ar" ? s[1] : s[0]}</option>)}
              </select>
            </div>
          )}
        </div>
        <div className="row">
          <div>
            <label htmlFor="mat">{T("mat")}</label>
            <select id="mat" value={choice.mat} onChange={(e) => upd({ mat: +e.target.value })}>
              {SUBJ[sys].map((s, i) => <option key={i} value={i}>{ui === "ar" ? s[1] : s[0]}</option>)}
            </select>
          </div>
          <div>
            <label htmlFor="lng">{T("lng")}</label>
            <select id="lng" value={choice.lng} onChange={(e) => upd({ lng: e.target.value as Lang | "auto" })}>
              {(["auto", "ar", "fr", "en"] as const).map((l) => <option key={l} value={l}>{lng(l)}</option>)}
            </select>
          </div>
          <div>
            <label htmlFor="qual">{T("qual")}</label>
            <select id="qual" value={choice.qualite} onChange={(e) => upd({ qualite: e.target.value as Qualite })} aria-describedby="qhelp">
              <option value="auto">{T("qAuto")}</option>
              <option value="standard">{T("qStd")}</option>
              <option value="superieure">{T("qSup")}</option>
            </select>
          </div>
          <div>
            <label htmlFor="niv">{T("niv")}</label>
            <select id="niv" value={choice.niveau} onChange={(e) => upd({ niveau: e.target.value as Niveau })}>
              {(["habituel", "facile", "difficile"] as const).map((n) => <option key={n} value={n}>{T(n)}</option>)}
            </select>
          </div>
        </div>
        <p className="note" id="qhelp">{T("qHelp")}</p>
        <label htmlFor="tit">{T("tit")}</label>
        <input id="tit" type="text" dir="auto" placeholder={T("titPh")} value={titre} onChange={(e) => setTitre(e.target.value)} />
        <label htmlFor="cons">{T("cons")}</label>
        <textarea id="cons" dir="auto" placeholder={T("consPh")} value={cons} onChange={(e) => setCons(e.target.value)} />
        <button className="main" disabled={busy} onClick={go}>{T("go")}</button>
        <p className={"status" + (status?.err ? " err" : "")} aria-live="polite">{status?.text}</p>
      </section>

      <section className="card" id="hist">
        <h2>{T("hist")}</h2>
        {rows.length === 0 && <p className="empty">{T("empty")}</p>}
        <ul id="list">
          {rows.map((r) => (
            <li key={r.id}>
              <div>
                <b dir="auto">{r.titre}</b>
                <small>
                  <span className="tag" dir="auto">{r.matiere}</span>
                  <span className="tag">{ui === "ar" ? r.meta?.clsAr || r.meta?.cls : r.meta?.cls}</span>
                  <span className="tag">{T(r.meta?.niveau || "habituel")}</span>
                  {r.meta?.modele && <span className="tag">{modelName(r.meta.modele)}</span>}
                  {new Date(r.created_at).toLocaleDateString(ui === "ar" ? "ar-TN" : "fr-FR")}
                </small>
              </div>
              <button className="sec" onClick={() => openRow(r)}>{T("open")}</button>
            </li>
          ))}
        </ul>
        <p className="note">{T("privacy")}</p>
      </section>

      {cur && (
        <section className="card" id="view" ref={viewRef}>
          <div className="bar">
            <div className="tabs">
              <button aria-pressed={mode === "sujet"} onClick={() => setMode("sujet")}>{T("tS")}</button>
              <button aria-pressed={mode === "corrige"} onClick={() => setMode("corrige")}>{T("tC")}</button>
            </div>
            <a className="sec" href={`/imprimer/${cur.id}?k=sujet`} target="_blank" rel="noopener">{T("pS")}</a>
            <a className="sec" href={`/imprimer/${cur.id}?k=corrige`} target="_blank" rel="noopener">{T("pC")}</a>
          </div>
          <div className="bar">
            <button className="sec" disabled={busy} onClick={() => rework("Fais une NOUVELLE évaluation sur la même leçon, PLUS FACILE (questions guidées, listes de mots, phrases simples), avec d’autres questions.", "facile", true)}>{T("vE")}</button>
            <button className="sec" disabled={busy} onClick={() => rework("Fais une AUTRE évaluation de même difficulté sur la même leçon, avec d’autres phrases, mots et nombres.", null, true)}>{T("vA")}</button>
            <button className="sec" disabled={busy} onClick={() => rework("Fais une NOUVELLE évaluation sur la même leçon, PLUS DIFFICILE (pièges, transformations, justifications, production écrite ou problème), avec d’autres questions.", "difficile", true)}>{T("vD")}</button>
            <button className="sec" onClick={del}>{delArm ? T("delC") : T("del")}</button>
          </div>
          <form className="modif" onSubmit={(e) => { e.preventDefault(); const m = mod.trim(); if (m) { rework("Modifie cette évaluation : " + m + ". Garde tout le reste identique.", null, false); setMod(""); } }}>
            <input type="text" dir="auto" placeholder={T("modPh")} value={mod} onChange={(e) => setMod(e.target.value)} />
            <button className="sec" disabled={busy}>{T("modGo")}</button>
          </form>
          <p className={"status" + (vstatus?.err ? " err" : "")} aria-live="polite">{vstatus?.text}</p>
          <div className="wrap">
            <div className="paper" dir={dirOf(cur.meta)} lang={langOf(cur.meta)} dangerouslySetInnerHTML={{ __html: sheetHtml(cur.data, cur.meta, mode === "corrige") }} />
          </div>
        </section>
      )}
    </main>
  );
}
