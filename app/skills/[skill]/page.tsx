import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";
import AdSlot from "@/components/AdSlot";
import { getSkill, skills } from "@/lib/skills";
import { getWord } from "@/lib/words";

export function generateStaticParams() {
  return skills.map((s) => ({ skill: s.slug }));
}

export async function generateMetadata({ params }: { params: Promise<{ skill: string }> }): Promise<Metadata> {
  const s = getSkill((await params).skill);
  return s ? { title: `IELTS ${s.title}: tips and key words`, description: s.blurb } : {};
}

export default async function SkillPage({ params }: { params: Promise<{ skill: string }> }) {
  const s = getSkill((await params).skill);
  if (!s) notFound();
  const key = s.words.map((w) => getWord(w)?.word).filter((w): w is NonNullable<typeof w> => !!w);

  return (
    <div className="wrap narrow-lg">
      <p className="crumb"><Link href="/skills">Skills</Link> / {s.title}</p>
      <h1><span aria-hidden>{s.icon}</span> IELTS {s.title}</h1>
      <p className="lead">{s.intro}</p>

      <h2 className="sec">Top tips</h2>
      <ol className="steps">
        {s.tips.map((t) => (
          <li key={t.title}>
            <strong>{t.title}</strong>
            <p>{t.body}</p>
          </li>
        ))}
      </ol>

      <AdSlot slot={process.env.NEXT_PUBLIC_ADSENSE_SLOT_SKILL} />

      <h2 className="sec">Common mistakes</h2>
      <ul className="bullets">{s.mistakes.map((m) => <li key={m}>{m}</li>)}</ul>

      <h2 className="sec">Daily routine</h2>
      <ul className="bullets">{s.routine.map((m) => <li key={m}>{m}</li>)}</ul>

      <h2 className="sec">Key words for {s.title}</h2>
      <ul className="chips">
        {key.map((w) => (
          <li key={w.slug}><Link href={`/word/${w.slug}`}>{w.word}</Link></li>
        ))}
      </ul>
      <div className="row">
        <Link className="btn primary lg" href="/practice">Practise spelling now</Link>
      </div>
    </div>
  );
}
