export type Lang = "fr" | "ar" | "en";
export type Ui = "fr" | "ar";
export type Niveau = "habituel" | "facile" | "difficile";
export type Sys = "tn" | "fr";
/** Teacher's quality choice: auto (by level), standard (Sonnet) or superieure (Opus). */
export type Qualite = "auto" | "standard" | "superieure";

export interface Item {
  enonce: string;
  points: number;
  choix: string[] | null;
  bonnes: number[] | null;
  reponse: string | null;
  lignes: number | null;
}
export interface Exercice {
  titre: string;
  consigne: string;
  points: number;
  banque: string[] | null;
  items: Item[];
}
export interface Competence {
  texte: string;
  exercices: string;
  points: number;
}
export interface Evaluation {
  titre: string;
  matiere: string;
  theme: string;
  competences: Competence[];
  exercices: Exercice[];
  remarques: string;
}
export interface Meta {
  sys: Sys;
  cls: string;
  clsAr: string;
  age: number;
  st: "prim" | "col" | "lyc";
  sec: string;
  subj: string;
  subjAr: string;
  lang: Lang;
  niveau: Niveau;
  qualite?: Qualite;
  /** Model that wrote the current version. */
  modele?: string;
}
export interface EvalRow {
  id: string;
  titre: string;
  matiere: string;
  meta: Meta;
  data: Evaluation;
  created_at: string;
}
