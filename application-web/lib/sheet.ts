import type { Evaluation, Item, Lang, Meta } from "./types";

// Renders the printable sheet as an HTML string. Every value coming from Claude is escaped.
export const esc = (s: unknown) =>
  String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]!);

interface Labels { name: string; date: string; note: string; comp: string; exs: string; acq: string; enc: string; non: string; corr: string; teacher: string; red: string; recap: string; compH: string; pts: string; pt: string; foot: string; L: string[]; dec: string }

const az = "abcdefghijklmnopqrstuvwxyz".split("");
export const SH: Record<Lang, Labels> = {
  fr: { name: "Prénom :", date: "Date :", note: "Note", comp: "Compétences évaluées", exs: "Exercices", acq: "Acquis", enc: "En cours", non: "Non acquis", corr: "Corrigé et barème", teacher: "ENSEIGNANT", red: "réponses attendues en rouge", recap: "Récapitulatif du barème", compH: "Compétence", pts: "Points", pt: "pt", foot: "Relis bien tes réponses avant de rendre ta copie. Bon courage !", L: az, dec: "," },
  ar: { name: "الاسم واللقب:", date: "التاريخ:", note: "العدد", comp: "الكفايات والمعايير المقيَّمة", exs: "التمارين", acq: "مكتسب", enc: "في طور الاكتساب", non: "غير مكتسب", corr: "الإصلاح وسلّم التنقيط", teacher: "خاص بالمدرّس", red: "الإجابات المنتظرة باللون الأحمر", recap: "ملخّص سلّم التنقيط", compH: "الكفاية", pts: "النقاط", pt: "ن", foot: "راجع إجاباتك جيّدًا قبل تسليم ورقتك. بالتوفيق!", L: ["أ", "ب", "ج", "د", "هـ", "و", "ز", "ح", "ط", "ي", "ك", "ل", "م", "ن"], dec: "," },
  en: { name: "Name:", date: "Date:", note: "Mark", comp: "Skills assessed", exs: "Exercises", acq: "Acquired", enc: "In progress", non: "Not yet", corr: "Answer key and marking", teacher: "TEACHER", red: "expected answers in red", recap: "Marking summary", compH: "Skill", pts: "Points", pt: "pt", foot: "Check your answers before handing in. Good luck!", L: az, dec: "." },
};

export const langOf = (m?: Partial<Meta> | null): Lang => (m?.lang && SH[m.lang] ? m.lang : "fr");
export const dirOf = (m?: Partial<Meta> | null) => (langOf(m) === "ar" ? "rtl" : "ltr");
export const total = (ev: Evaluation) => ev.exercices.reduce((s, e) => s + (+e.points || 0), 0);

const fmt = (n: unknown, S: Labels) => String(Math.round((+(n as number) || 0) * 100) / 100).replace(".", S.dec);
const blanks = (t: string, K: boolean) =>
  esc(t).replace(/\[\[(.+?)\]\]/g, (_m, a) => (K ? `<span class="bl a">${a}</span>` : '<span class="bl"></span>'));

function item(it: Item, i: number, K: boolean, S: Labels) {
  let h = `<div class="it"><div class="q"><b>${S.L[i] ?? i + 1})</b> ${blanks(it.enonce, K)}${K && it.points ? ` <span class="pt">(${fmt(it.points, S)} ${S.pt})</span>` : ""}</div>`;
  if (it.choix && it.choix.length) {
    const ok = new Set(it.bonnes ?? []);
    h += `<div class="ch">${it.choix.map((c, j) => `<span><i class="bx${K && ok.has(j) ? " x" : ""}"></i>${esc(c)}</span>`).join("")}</div>`;
  } else if (it.reponse) {
    h += K ? `<div class="ans">${esc(it.reponse)}</div>` : '<div class="ln"></div>'.repeat(Math.min(8, Math.max(1, +(it.lignes ?? 2) || 2)));
  }
  return h + "</div>";
}

export function sheetHtml(ev: Evaluation, meta: Partial<Meta> | null, K: boolean): string {
  const S = SH[langOf(meta)];
  const tot = total(ev);
  const comp = ev.competences ?? [];
  const cl = meta?.lang === "ar" ? meta?.clsAr || meta?.cls : meta?.cls;
  let h =
    `<div class="hd"><div><div class="th">${esc(ev.matiere)}${cl ? " · " + esc(cl) : ""}${ev.theme ? " · " + esc(ev.theme) : ""}</div>` +
    `<h1>${K ? `${S.corr} <span class="tag">${S.teacher}</span>` : esc(ev.titre)}</h1>` +
    (K ? `<div class="rq">${esc(ev.titre)} · ${S.red}</div>` : `<div class="id"><span>${S.name}</span><span>${S.date}</span></div>`) +
    `</div><div class="nt"><small>${S.note}</small><b>${K ? `<em>${fmt(tot, S)}</em>` : "&nbsp;&nbsp;&nbsp;"} / ${fmt(tot, S)}</b></div></div>`;
  if (!K && comp.length)
    h += `<table><tr><th>${S.comp}</th><th>${S.exs}</th><th>${S.acq}</th><th>${S.enc}</th><th>${S.non}</th></tr>${comp
      .map((c) => `<tr><td>${esc(c.texte)}</td><td class="m">${esc(c.exercices)}</td><td class="c"></td><td class="c"></td><td class="c"></td></tr>`)
      .join("")}</table>`;
  ev.exercices.forEach((e, n) => {
    h += `<div class="ex"><h2><span class="n">${n + 1}</span>${esc(e.titre)}<span class="p">… / ${fmt(e.points, S)}</span></h2>`;
    if (e.consigne) h += `<p class="cs">${esc(e.consigne)}</p>`;
    if (e.banque && e.banque.length) h += `<div class="bk">${e.banque.map(esc).join(" · ")}</div>`;
    h += (e.items ?? []).map((it, i) => item(it, i, K, S)).join("") + "</div>";
  });
  if (K) {
    if (comp.length)
      h += `<div class="ex"><h2><span class="n">✓</span>${S.recap}<span class="p">${fmt(tot, S)}</span></h2><table><tr><th>${S.compH}</th><th>${S.exs}</th><th>${S.pts}</th></tr>${comp
        .map((c) => `<tr><td>${esc(c.texte)}</td><td class="m">${esc(c.exercices)}</td><td class="m">${fmt(c.points, S)}</td></tr>`)
        .join("")}</table></div>`;
    if (ev.remarques) h += `<p class="rq" style="margin-top:8px">${esc(ev.remarques)}</p>`;
  } else h += `<p class="ft">${S.foot}</p>`;
  return h;
}
