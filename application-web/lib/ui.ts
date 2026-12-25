import { cookies } from "next/headers";
import type { Ui } from "./types";

export async function getUi(): Promise<Ui> {
  return (await cookies()).get("ui")?.value === "ar" ? "ar" : "fr";
}
