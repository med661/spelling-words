import type { Metadata } from "next";
import Link from "next/link";
import { themes } from "@/lib/themes";
import { words } from "@/lib/words";

export const metadata: Metadata = {
  title: "IELTS vocabulary themes",
  description: "IELTS spelling words grouped by topic: family, technology, health, environment, education, work, travel, society and charts.",
};

export default function Themes() {
  return (
    <div className="wrap">
      <h1>IELTS themes</h1>
      <p className="lead muted">Learn words by topic, the way they appear in the test. Pick a theme to see its words and the IELTS questions it often matches.</p>
      <ul className="skill-grid big">
        {themes.map((t) => {
          const n = words.filter((w) => w.theme === t.id).length;
          return (
            <li key={t.id}>
              <Link href={`/themes/${t.id}`} className="skill-card">
                <span className="skill-ico" aria-hidden>{t.icon}</span>
                <strong>{t.title}</strong>
                <span className="muted">{t.blurb}</span>
                <span className="more">{n} words →</span>
              </Link>
            </li>
          );
        })}
      </ul>
    </div>
  );
}
