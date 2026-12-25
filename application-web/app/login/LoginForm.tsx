"use client";
import { useState } from "react";
import { useRouter } from "next/navigation";
import { sendCode, verifyCode } from "@/app/actions";
import { t } from "@/lib/catalog";
import type { Ui } from "@/lib/types";

export default function LoginForm({ ui }: { ui: Ui }) {
  const router = useRouter();
  const [email, setEmail] = useState("");
  const [code, setCode] = useState("");
  const [step, setStep] = useState<"email" | "code">("email");
  const [busy, setBusy] = useState(false);
  const [msg, setMsg] = useState<{ text: string; err?: boolean } | null>(null);

  const send = async (e: React.FormEvent) => {
    e.preventDefault();
    setBusy(true);
    const r = await sendCode(email);
    setBusy(false);
    if (r.ok) { setStep("code"); setMsg({ text: t(ui, "sent") }); }
    else setMsg({ text: t(ui, "sendErr"), err: true });
  };
  const verify = async (e: React.FormEvent) => {
    e.preventDefault();
    setBusy(true);
    const r = await verifyCode(email, code);
    setBusy(false);
    if (r.ok) router.replace("/");
    else setMsg({ text: t(ui, "badCode"), err: true });
  };

  return step === "email" ? (
    <form onSubmit={send}>
      <label htmlFor="email">{t(ui, "email")}</label>
      <input id="email" type="email" required autoComplete="email" dir="ltr" value={email} onChange={(e) => setEmail(e.target.value)} />
      <button className="main" disabled={busy}>{t(ui, "send")}</button>
      {msg && <p className={"status" + (msg.err ? " err" : "")} aria-live="polite">{msg.text}</p>}
    </form>
  ) : (
    <form onSubmit={verify}>
      {msg && <p className={"status" + (msg.err ? " err" : "")} aria-live="polite">{msg.text}</p>}
      <label htmlFor="code">{t(ui, "code")}</label>
      <input id="code" type="text" inputMode="numeric" autoComplete="one-time-code" dir="ltr" required value={code} onChange={(e) => setCode(e.target.value)} />
      <button className="main" disabled={busy}>{t(ui, "verify")}</button>
      <p><button type="button" className="link" onClick={() => { setStep("email"); setMsg(null); setCode(""); }}>{t(ui, "other")}</button></p>
    </form>
  );
}
