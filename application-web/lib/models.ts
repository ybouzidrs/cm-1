import "server-only";
import type { Meta, Qualite } from "./types";

export const OPUS = "claude-opus-5-6";
export const SONNET = "claude-sonnet-5-6";
export type Effort = "low" | "medium" | "high";
export type Kind = "new" | "variant" | "modif";

const efforts = new Set(["low", "medium", "high"]);
const envEffort = (name: string, def: Effort): Effort => {
  const v = (process.env[name] ?? "").trim().toLowerCase();
  return efforts.has(v) ? (v as Effort) : def;
};

/**
 * Picks the model for one generation.
 * - MODELE_PAR_DEFAUT=opus|sonnet forces one model for everything (useful to compare);
 *   "auto" (default) applies the rules below.
 * - The teacher's choice wins: "standard" = Sonnet, "superieure" = Opus.
 * - Otherwise: short edits go to Sonnet; new tests and variants go to Sonnet in primary school
 *   and to Opus from collège upwards.
 */
export function chooseModel(meta: Meta, kind: Kind, qualite: Qualite): { model: string; effort: Effort } {
  const forced = (process.env.MODELE_PAR_DEFAUT ?? "auto").trim().toLowerCase();
  let opus: boolean;
  if (forced === "opus") opus = true;
  else if (forced === "sonnet") opus = false;
  else if (qualite === "superieure") opus = true;
  else if (qualite === "standard") opus = false;
  else if (kind === "modif") opus = false;
  else opus = meta.st !== "prim";
  return opus
    ? { model: OPUS, effort: envEffort("EFFORT_OPUS", "high") }
    : { model: SONNET, effort: envEffort("EFFORT_SONNET", "high") };
}

// Approximate USD price per million tokens (input, output), for the cost log.
// Includes the models the server-side fallback can switch to.
const PRICES: Record<string, [number, number]> = {
  "claude-opus-5-6": [4, 20], "claude-opus-5-5": [4, 20], "claude-opus-5": [5, 25], "claude-opus-4-8": [5, 25],
  "claude-sonnet-5-6": [2, 10], "claude-sonnet-5-5": [2, 10], "claude-sonnet-5": [2, 10],
};
export function costUsd(model: string, input: number, output: number) {
  const [pi, po] = PRICES[model] ?? (model.includes("sonnet") ? [2, 10] : [5, 25]);
  return (input * pi + output * po) / 1e6;
}

export const modelLabel = (model: string) => (model.includes("sonnet") ? "Sonnet" : model.includes("opus") ? "Opus" : model);
