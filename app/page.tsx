"use client";

import Link from "next/link";
import { useMemo, useState } from "react";
import AdSlot from "@/components/AdSlot";
import { skills } from "@/lib/skills";
import { themes, type ThemeId } from "@/lib/themes";
import { words } from "@/lib/words";

const PAGE = 120;

type Filter = "all" | "voiced" | ThemeId;

export default function Home() {
  const [q, setQ] = useState("");
  const [filter, setFilter] = useState<Filter>("all");
  const [limit, setLimit] = useState(PAGE);

  const list = useMemo(() => {
    const s = q.trim().toLowerCase();
    return words
      .map((w, i) => ({ w, n: i + 1 }))
      .filter(({ w }) => (filter === "all" ? true : filter === "voiced" ? w.voiced || w.theme === "vowels" : w.theme === filter))
      .filter(({ w }) => !s || w.slug.includes(s) || w.meaning.toLowerCase().includes(s));
  }, [q, filter]);

  return (
    <>
      <section className="hero">
        <div className="hero-in">
          <p className="eyebrow">Free IELTS spelling practice</p>
          <h1>Spell the words that cost IELTS candidates marks</h1>
          <p className="lead">
            Watch each word spelled letter by letter, hear it, then write it from dictation. Built for Listening and Writing, with
            tips for every IELTS skill.
          </p>
          <div className="row">
            <Link className="btn primary lg" href="/practice">Start a 10-word round</Link>
            <Link className="btn lg" href="/skills">Explore IELTS skills</Link>
          </div>
          <ul className="stats" aria-label="What you get">
            <li><strong>{words.length}</strong><span>essential words</span></li>
            <li><strong>{themes.length}</strong><span>IELTS themes</span></li>
            <li><strong>4</strong><span>IELTS skill guides</span></li>
          </ul>
        </div>
      </section>

      <div className="wrap">
        <section aria-labelledby="themes-h">
          <h2 id="themes-h" className="sec">Learn by theme</h2>
          <ul className="chips big">
            {themes.map((t) => (
              <li key={t.id}>
                <Link href={`/themes/${t.id}`}><span aria-hidden>{t.icon}</span> {t.title}</Link>
              </li>
            ))}
          </ul>
        </section>

        <section aria-labelledby="skills-h">
          <h2 id="skills-h" className="sec">Train every IELTS skill</h2>
          <ul className="skill-grid">
            {skills.map((s) => (
              <li key={s.slug}>
                <Link href={`/skills/${s.slug}`} className="skill-card">
                  <span className="skill-ico" aria-hidden>{s.icon}</span>
                  <strong>{s.title}</strong>
                  <span className="muted">{s.blurb}</span>
                </Link>
              </li>
            ))}
          </ul>
        </section>

        <AdSlot slot={process.env.NEXT_PUBLIC_ADSENSE_SLOT_HOME} />

        <section aria-labelledby="words-h">
          <h2 id="words-h" className="sec">All {words.length} words</h2>
          <p className="muted">Vowels are highlighted in each video. Pick a word to watch, listen and practise it.</p>
          <div className="toolbar">
            <input
              type="search"
              value={q}
              onChange={(e) => { setQ(e.target.value); setLimit(PAGE); }}
              placeholder="Search a word or a meaning"
              aria-label="Search words"
            />
            <div className="seg" role="group" aria-label="Filter">
              <button className={filter === "all" ? "on" : ""} onClick={() => { setFilter("all"); setLimit(PAGE); }} aria-pressed={filter === "all"}>
                All
              </button>
              <button className={filter === "voiced" ? "on" : ""} onClick={() => { setFilter("voiced"); setLimit(PAGE); }} aria-pressed={filter === "voiced"}>
                A / E / I words
              </button>
            </div>
            <select value={filter} onChange={(e) => { setFilter(e.target.value as Filter); setLimit(PAGE); }} aria-label="Filter by theme">
              <option value="all">All themes</option>
              {themes.map((t) => <option key={t.id} value={t.id}>{t.title}</option>)}
            </select>
          </div>
          <p className="muted" aria-live="polite">{list.length} words</p>
          {list.length === 0 && <p className="card">No word matches &quot;{q}&quot;. Try a shorter search.</p>}
          <ul className="grid">
            {list.slice(0, limit).map(({ w, n }) => (
              <li key={w.slug}>
                <Link href={`/word/${w.slug}`} className="tile">
                  <span className="num">{n}</span>
                  <strong>{w.word}</strong>
                  <span className="pron-s">{w.pron}</span>
                  <span className="muted">{w.meaning}</span>
                </Link>
              </li>
            ))}
          </ul>
          {list.length > limit && (
            <div className="row" style={{ justifyContent: "center" }}>
              <button className="primary" onClick={() => setLimit((l) => l + PAGE)}>
                Show more ({list.length - limit} left)
              </button>
            </div>
          )}
        </section>
      </div>
    </>
  );
}
