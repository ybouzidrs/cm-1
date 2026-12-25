import "server-only";
import type { Meta, Niveau } from "./types";

// JSON schema for structured outputs: every object closed, every key required, nulls where optional.
const nullableStrArr = { anyOf: [{ type: "array", items: { type: "string" } }, { type: "null" }] };
export const EVAL_SCHEMA = {
  type: "object",
  additionalProperties: false,
  required: ["titre", "matiere", "theme", "competences", "exercices", "remarques"],
  properties: {
    titre: { type: "string" },
    matiere: { type: "string" },
    theme: { type: "string" },
    competences: {
      type: "array",
      items: {
        type: "object", additionalProperties: false, required: ["texte", "exercices", "points"],
        properties: { texte: { type: "string" }, exercices: { type: "string" }, points: { type: "number" } },
      },
    },
    exercices: {
      type: "array",
      items: {
        type: "object", additionalProperties: false, required: ["titre", "consigne", "points", "banque", "items"],
        properties: {
          titre: { type: "string" }, consigne: { type: "string" }, points: { type: "number" }, banque: nullableStrArr,
          items: {
            type: "array",
            items: {
              type: "object", additionalProperties: false,
              required: ["enonce", "points", "choix", "bonnes", "reponse", "lignes"],
              properties: {
                enonce: { type: "string" },
                points: { type: "number" },
                choix: nullableStrArr,
                bonnes: { anyOf: [{ type: "array", items: { type: "integer" } }, { type: "null" }] },
                reponse: { type: ["string", "null"] },
                lignes: { type: ["integer", "null"] },
              },
            },
          },
        },
      },
    },
    remarques: { type: "string" },
  },
} as const;

export const FORMAT = `FORMAT DE LA RÉPONSE (objet JSON imposé) :
- "competences" : 4 à 6 compétences ; "exercices" indique les numéros concernés (ex. "1 · 2") ; "points" leur part du barème.
- Chaque exercice : "titre", "consigne", "points", "banque" (liste de mots ou de signes à placer, sinon null) et "items".
- Trois sortes d'items (les champs inutiles valent null) :
  1. Texte à trous : les réponses attendues sont entre doubles crochets dans "enonce", par exemple « Le [[noyau]] est au centre de la Terre. » ; choix, bonnes, reponse et lignes valent null.
  2. Choix (QCM, vrai ou faux) : "choix" donne les propositions, "bonnes" les numéros des bonnes réponses à partir de 0 ; reponse et lignes valent null.
  3. Réponse rédigée ou calcul : "reponse" donne la réponse modèle (étapes de calcul, critères, réponses à accepter) et "lignes" le nombre de lignes à laisser (1 à 8) ; choix et bonnes valent null.
- La somme des points des items d'un exercice est égale aux points de l'exercice.
- "remarques" : conseils pour corriger (pièges, réponses à accepter, points partiels).
- Toutes les valeurs sont dans la langue de l'évaluation.`;

export function rules(m: Meta): string {
  const pays = m.sys === "tn" ? "en Tunisie" : "en France";
  const prog =
    m.sys === "tn"
      ? `Respecte le programme officiel tunisien (ministère de l'Éducation) pour ce niveau, avec la terminologie des manuels scolaires tunisiens et la présentation habituelle des devoirs et des examens tunisiens (supports / أسناد, consignes / تعليمات, barème par question).${m.st === "prim" ? " Au primaire, la grille de compétences peut suivre les critères d’évaluation (مع1، مع2، مع3…), dont des critères de perfectionnement." : ""}${m.cls.includes("baccalauréat") ? " Pour le baccalauréat, imite la structure et l’exigence des épreuves du baccalauréat tunisien de cette section." : ""}`
      : "Respecte les programmes de l'Éducation nationale française pour ce niveau.";
  const lg =
    m.lang === "ar"
      ? `LANGUE : rédige TOUTE l'évaluation en arabe standard (فصحى) : titres, consignes, questions, choix, corrigé, compétences et remarques. Utilise les chiffres 0-9.${m.subj === "Mathématiques" || m.subj === "Éveil scientifique" ? " Utilise les symboles et la terminologie mathématique arabes des manuels tunisiens." : ""}`
      : m.lang === "en"
        ? "LANGUAGE: write the WHOLE test in English (titles, instructions, questions, answer key, skills and remarks)."
        : `LANGUE : rédige l'évaluation en français.${m.subj === "Anglais" ? " Les consignes sont en français et le contenu à apprendre en anglais." : ""}`;
  const nb =
    m.st === "prim"
      ? "6 à 9 exercices variés : texte à trous, QCM, vrai ou faux, compléter, transformer, questions où l’élève justifie, petite production écrite si c’est pertinent."
      : m.st === "col"
        ? "5 à 8 exercices variés (questions de cours, applications, problèmes, analyse de documents, rédaction courte), du plus simple au plus complexe."
        : "3 à 6 exercices ou parties, du niveau d’une épreuve écrite de lycée (questions de cours, exercices d’application, problème ou étude de documents, rédaction argumentée selon la matière).";
  return `Tu es un(e) enseignant(e) expérimenté(e) ${pays}, en classe de ${m.cls}${m.sec ? ", section " + m.sec : ""} (élèves d'environ ${m.age} ans), matière : ${m.subj}. Tu prépares une évaluation imprimable avec son corrigé et son barème.
RÈGLES :
- Utilise UNIQUEMENT le contenu des leçons fournies, sans sortir du cadre du niveau. Reprends le vocabulaire, les règles et les exemples de la leçon, mais avec d'autres phrases, mots ou nombres pour ne pas recopier les exercices déjà faits. Couvre tout le contenu de la leçon.
- ${prog}
- ${nb}
- Total EXACTEMENT 20 points, barème précis par question (quarts de point possibles).
- Consignes claires et adaptées à l'âge des élèves.
- Corrigé exact et vérifié (calculs refaits, orthographe parfaite).
${lg}`;
}

export function niveauTxt(n: Niveau) {
  return n === "facile"
    ? "DIFFICULTÉ : plus facile que d’habitude (questions guidées, listes de mots, phrases simples, peu de rédaction)."
    : n === "difficile"
      ? "DIFFICULTÉ : plus difficile que d’habitude (pièges, transformations, justifications, production écrite ou problème plus complexe)."
      : "DIFFICULTÉ : habituelle.";
}

// Approximate USD price per million tokens, used for the cost log.
const PRICES: Record<string, [number, number]> = {
  "claude-opus-5-6": [4, 20], "claude-opus-5-5": [4, 20], "claude-opus-5": [5, 25], "claude-opus-4-8": [5, 25],
};
export function costUsd(model: string, input: number, output: number) {
  const [pi, po] = PRICES[model] ?? [5, 25];
  return (input * pi + output * po) / 1e6;
}
