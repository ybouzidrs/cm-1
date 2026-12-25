"use client";
import { useRouter } from "next/navigation";
import { setUi } from "@/app/actions";
import type { Ui } from "@/lib/types";

export default function UiToggle({ ui }: { ui: Ui }) {
  const router = useRouter();
  const pick = async (v: Ui) => {
    await setUi(v);
    router.refresh();
  };
  return (
    <div className="ui" role="group" aria-label="Langue / اللغة">
      <button lang="fr" aria-pressed={ui === "fr"} onClick={() => pick("fr")}>Français</button>
      <button lang="ar" aria-pressed={ui === "ar"} onClick={() => pick("ar")}>العربية</button>
    </div>
  );
}
