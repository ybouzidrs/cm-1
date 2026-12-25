import "server-only";
import Anthropic from "@anthropic-ai/sdk";
import { EVAL_SCHEMA } from "./prompt";
import type { Effort } from "./models";
import type { Evaluation } from "./types";

export class GenError extends Error {
  constructor(public code: string, message: string) { super(message); }
}

export interface GenResult { ev: Evaluation; model: string; input: number; output: number }

// One Claude call (Opus or Sonnet): structured JSON output, adaptive thinking,
// server-side refusal fallback ("default" lets the API pick the right fallback for each model).
export async function generateEval(
  client: Anthropic,
  content: Anthropic.Beta.BetaContentBlockParam[],
  onProgress: (chars: number) => void,
  opts: { model: string; effort: Effort },
): Promise<GenResult> {
  const s = client.beta.messages.stream({
    model: opts.model,
    max_tokens: 32000,
    betas: ["server-side-fallback-2026-07-01"],
    fallbacks: "default",
    thinking: { type: "adaptive" },
    output_config: { effort: opts.effort, format: { type: "json_schema", schema: EVAL_SCHEMA } },
    messages: [{ role: "user", content }],
  });
  let n = 0, last = 0;
  s.on("text", (d) => {
    n += d.length;
    const now = Date.now();
    if (now - last > 500) { last = now; onProgress(n); }
  });
  const msg = await s.finalMessage();
  const stop = msg.stop_reason as string;
  if (stop === "refusal") throw new GenError(stop, "Claude a refusé cette demande.");
  if (stop !== "end_turn") throw new GenError(stop, "La réponse de Claude est incomplète. Réessaie.");
  const texts = msg.content.filter((b): b is Anthropic.Beta.BetaTextBlock => b.type === "text");
  let ev: Evaluation;
  try {
    ev = JSON.parse(texts[texts.length - 1]?.text ?? "");
  } catch {
    throw new GenError("parse", "La réponse de Claude est illisible. Réessaie.");
  }
  if (!Array.isArray(ev.exercices) || !ev.exercices.length) throw new GenError("empty", "La réponse de Claude est incomplète. Réessaie.");
  return { ev, model: msg.model, input: msg.usage.input_tokens, output: msg.usage.output_tokens };
}
