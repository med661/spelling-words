import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import AdSlot from "@/components/AdSlot";
import { getTheme, themes } from "@/lib/themes";
import { words } from "@/lib/words";

export function generateStaticParams() {
  return themes.map((t) => ({ theme: t.id }));
}

export async function generateMetadata({ params }: { params: Promise<{ theme: string }> }): Promise<Metadata> {
  const t = getTheme((await params).theme);
  return t ? { title: `IELTS ${t.title} vocabulary`, description: t.blurb } : {};
}

export default async function ThemePage({ params }: { params: Promise<{ theme: string }> }) {
  const t = getTheme((await params).theme);
  if (!t) notFound();
  const list = words.filter((w) => w.theme === t.id);

  return (
    <div className="wrap">
      <p className="crumb"><Link href="/themes">Themes</Link> / {t.title}</p>
      <h1><span aria-hidden>{t.icon}</span> {t.title}</h1>
      <p className="lead">{t.blurb} {list.length} words to learn and spell.</p>
      <div className="row">
        <Link className="btn primary lg" href={`/practice?theme=${t.id}`}>Practise this theme</Link>
      </div>

      <h2 className="sec">Where it appears in IELTS</h2>
      <ul className="bullets">{t.topics.map((x) => <li key={x}>{x}</li>)}</ul>

      <AdSlot slot={process.env.NEXT_PUBLIC_ADSENSE_SLOT_SKILL} />

      <h2 className="sec">Words</h2>
      <ul className="grid">
        {list.map((w) => (
          <li key={w.slug}>
            <Link href={`/word/${w.slug}`} className="tile">
              <strong>{w.word}</strong>
              <span className="pron-s">{w.pron}</span>
              <span className="muted">{w.meaning}</span>
            </Link>
          </li>
        ))}
      </ul>
    </div>
  );
}
