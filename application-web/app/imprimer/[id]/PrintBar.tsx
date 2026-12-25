"use client";
import { useEffect } from "react";

export default function PrintBar({ label, hint, back }: { label: string; hint: string; back: string }) {
  useEffect(() => {
    document.body.classList.add("print");
    return () => document.body.classList.remove("print");
  }, []);
  return (
    <div className="printbar">
      <button onClick={() => window.print()}>{label}</button>
      <a href="/">{back}</a>
      <p>{hint}</p>
    </div>
  );
}
