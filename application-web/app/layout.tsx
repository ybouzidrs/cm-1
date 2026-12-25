import type { Metadata } from "next";
import { getUi } from "@/lib/ui";
import "./globals.css";

export const metadata: Metadata = {
  title: "Atelier d'évaluations",
  description: "Des évaluations sur 20 et leurs corrigés, préparés par Claude à partir des photos d'une leçon.",
};

export default async function RootLayout({ children }: { children: React.ReactNode }) {
  const ui = await getUi();
  return (
    <html lang={ui} dir={ui === "ar" ? "rtl" : "ltr"}>
      <head>
        <link rel="preconnect" href="https://fonts.googleapis.com" />
        <link
          rel="stylesheet"
          href="https://fonts.googleapis.com/css2?family=Andika:wght@400;700&family=Lilita+One&family=Cairo:wght@600;800&family=Noto+Sans+Arabic:wght@400;700&display=swap"
        />
      </head>
      <body>{children}</body>
    </html>
  );
}
