import type { Metadata } from "next";
import Link from "next/link";
import { skills } from "@/lib/skills";

export const metadata: Metadata = {
  title: "IELTS skills: Listening, Reading, Writing and Speaking",
  description: "Practical tips, common mistakes and daily routines for each IELTS skill, linked to the spelling words you need.",
};

export default function Skills() {
  return (
    <div className="wrap">
      <h1>IELTS skills guide</h1>
      <p className="lead muted">
        Spelling matters in every part of the test. Choose a skill to see how to prepare and which words to learn first.
      </p>
      <ul className="skill-grid big">
        {skills.map((s) => (
          <li key={s.slug}>
            <Link href={`/skills/${s.slug}`} className="skill-card">
              <span className="skill-ico" aria-hidden>{s.icon}</span>
              <strong>{s.title}</strong>
              <span className="muted">{s.blurb}</span>
              <span className="more">Read the guide →</span>
            </Link>
          </li>
        ))}
      </ul>
    </div>
  );
}
