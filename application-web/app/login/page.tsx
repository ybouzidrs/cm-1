import { getUi } from "@/lib/ui";
import { t } from "@/lib/catalog";
import UiToggle from "@/components/UiToggle";
import LoginForm from "./LoginForm";

export default async function LoginPage({ searchParams }: { searchParams: Promise<{ erreur?: string }> }) {
  const ui = await getUi();
  const { erreur } = await searchParams;
  return (
    <>
      <header>
        <div><h1>{t(ui, "title")}</h1><p>{t(ui, "sub")}</p></div>
        <UiToggle ui={ui} />
      </header>
      <main className="narrow">
        <section className="card">
          <h2>{t(ui, "login")}</h2>
          <p>{t(ui, "loginIntro")}</p>
          {erreur && <p className="status err">{t(ui, "badCode")}</p>}
          <LoginForm ui={ui} />
        </section>
      </main>
    </>
  );
}
