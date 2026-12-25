"use server";
import { cookies } from "next/headers";
import { redirect } from "next/navigation";
import { supabaseServer } from "@/lib/supabase/server";

export async function sendCode(email: string): Promise<{ ok: boolean }> {
  const clean = email.trim().toLowerCase();
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(clean)) return { ok: false };
  const supabase = await supabaseServer();
  const { error } = await supabase.auth.signInWithOtp({ email: clean, options: { shouldCreateUser: true } });
  if (error) console.error(error);
  return { ok: !error };
}

export async function verifyCode(email: string, code: string): Promise<{ ok: boolean }> {
  const supabase = await supabaseServer();
  const { error } = await supabase.auth.verifyOtp({ email: email.trim().toLowerCase(), token: code.trim(), type: "email" });
  return { ok: !error };
}

export async function logout() {
  const supabase = await supabaseServer();
  await supabase.auth.signOut();
  redirect("/login");
}

export async function setUi(ui: "fr" | "ar") {
  (await cookies()).set("ui", ui, { path: "/", maxAge: 60 * 60 * 24 * 365, sameSite: "lax" });
}
