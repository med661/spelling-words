import type { Metadata, Viewport } from "next";
import Link from "next/link";
import Script from "next/script";
import Logo from "@/components/Logo";
import "./globals.css";

const SITE = process.env.NEXT_PUBLIC_SITE_URL ?? "http://localhost:3000";
const ADSENSE = process.env.NEXT_PUBLIC_ADSENSE_CLIENT;

export const metadata: Metadata = {
  metadataBase: new URL(SITE),
  title: { default: "IELTS Spell – IELTS spelling words by theme, with video and dictation", template: "%s | IELTS Spell" },
  description:
    "Free IELTS spelling practice: hundreds of essential words in 29 themes with animated videos, pronunciation, dictation and tips for Listening, Reading, Writing and Speaking.",
  openGraph: { title: "IELTS Spell", description: "Learn and practise IELTS spelling words by theme.", type: "website", siteName: "IELTS Spell" },
};

export const viewport: Viewport = { width: "device-width", initialScale: 1, themeColor: "#1d3a8a" };

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        <a className="skip" href="#main">Skip to content</a>
        <header className="top">
          <div className="top-in">
            <Link href="/" className="brand" aria-label="IELTS Spell home">
              <Logo height={34} />
            </Link>
            <nav aria-label="Main">
              <Link href="/">Words</Link>
              <Link href="/themes">Themes</Link>
              <Link href="/skills">Skills</Link>
              <Link href="/practice" className="nav-cta">Practice</Link>
            </nav>
          </div>
        </header>
        <main id="main">{children}</main>
        <footer className="foot">
          <div className="foot-in">
            <div>
              <Logo height={30} />
              <p className="muted">Free spelling practice for IELTS candidates.</p>
            </div>
            <nav aria-label="Footer">
              <Link href="/themes">Themes</Link>
              <Link href="/skills">IELTS skills</Link>
              <Link href="/practice">Practice</Link>
              <Link href="/about">About</Link>
              <Link href="/contact">Contact</Link>
              <Link href="/privacy">Privacy Policy</Link>
              <Link href="/terms">Terms</Link>
            </nav>
          </div>
          <p className="disclaimer">
            IELTS is a trademark of its owners (British Council, IDP: IELTS Australia and Cambridge University Press &amp; Assessment). IELTS Spell is an
            independent study site and is not affiliated with, endorsed or approved by them.
          </p>
        </footer>
        {ADSENSE && (
          <Script
            async
            src={`https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=${ADSENSE}`}
            crossOrigin="anonymous"
            strategy="afterInteractive"
          />
        )}
      </body>
    </html>
  );
}
