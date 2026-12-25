import { redirect } from "next/navigation";
import { getUi } from "@/lib/ui";
import { t } from "@/lib/catalog";
import { isAllowed, supabaseServer } from "@/lib/supabase/server";
import type { EvalRow } from "@/lib/types";
import UiToggle from "@/components/UiToggle";
import Atelier from "@/components/Atelier";
import { logout } from "./actions";

export default async function Home() {
  const ui = await getUi();
  const supabase = await supabaseServer();
  const { data } = await supabase.auth.getUser();
  if (!data.user) redirect("/login");
  const allowed = isAllowed(data.user.email);
  const { data: rows } = await supabase
    .from("evaluations")
    .select("id, titre, matiere, meta, data, created_at")
    .order("created_at", { ascending: false })
    .limit(200);
  return (
    <>
      <header>
        <div><h1>{t(ui, "title")}</h1><p>{t(ui, "sub")}</p></div>
        <div className="who">
          <small dir="ltr">{data.user.email}</small>
          <UiToggle ui={ui} />
          <form action={logout}><button>{t(ui, "logout")}</button></form>
        </div>
      </header>
      {allowed ? (
        <Atelier ui={ui} initial={(rows ?? []) as EvalRow[]} />
      ) : (
        <main className="narrow"><section className="card"><p>{t(ui, "notAllowed")}</p></section></main>
      )}
    </>
  );
}
