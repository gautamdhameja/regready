import type { Metadata } from "next";
import { Public_Sans, Source_Serif_4 } from "next/font/google";
import Script from "next/script";
import type { ReactNode } from "react";
import "./globals.css";

// Public Sans for the interface and answers. Source Serif 4 for the text of
// the law, so provisions read differently from the model's words.
const sans = Public_Sans({ subsets: ["latin"], variable: "--font-sans" });
const serif = Source_Serif_4({ subsets: ["latin"], variable: "--font-serif" });

export const metadata: Metadata = {
  title: "regready",
  description: "Find and cite the provisions of five EU digital regulations.",
};

// Applies a theme chosen with the switch in the top bar before the page
// paints, so a light choice does not flash dark first. Storage can be
// blocked, so the read is guarded.
const THEME_SCRIPT = `try {
  const theme = localStorage.getItem("regready-theme");
  if (theme === "light" || theme === "dark") document.documentElement.dataset.theme = theme;
} catch {}`;

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    // The script above may set data-theme before React loads, so the
    // attribute can differ from the server's HTML.
    <html lang="en" className={`${sans.variable} ${serif.variable}`} suppressHydrationWarning>
      <body>
        {/* beforeInteractive puts the script in <head>, run before the page loads. */}
        <Script id="theme" strategy="beforeInteractive">
          {THEME_SCRIPT}
        </Script>
        {children}
      </body>
    </html>
  );
}
