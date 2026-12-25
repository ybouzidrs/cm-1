import { notFound } from "next/navigation";
import { getUi } from "@/lib/ui";
import { t } from "@/lib/catalog";
import { dirOf, langOf, sheetHtml } from "@/lib/sheet";
import { supabaseServer } from "@/lib/supabase/server";
import type { Evaluation, Meta } from "@/lib/types";
import PrintBar from "./PrintBar";

export default async function PrintPage({ params, searchParams }: { params: Promise<{ id: string }>; searchParams: Promise<{ k?: string }> }) {
  const { id } = await params;
  const { k } = await searchParams;
  const ui = await getUi();
  const supabase = await supabaseServer();
  const { data: row } = await supabase.from("evaluations").select("data, meta").eq("id", id).single();
  if (!row) notFound();
  const meta = row.meta as Meta;
  return (
    <div className="print-root">
      <PrintBar label={t(ui, "print")} hint={t(ui, "printHint")} back={t(ui, "back")} />
      <div className="paper" dir={dirOf(meta)} lang={langOf(meta)} dangerouslySetInnerHTML={{ __html: sheetHtml(row.data as Evaluation, meta, k === "corrige") }} />
    </div>
  );
}
