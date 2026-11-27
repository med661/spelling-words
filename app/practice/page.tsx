"use client";

import { Suspense, useEffect, useState } from "react";
import { useSearchParams } from "next/navigation";
import Dictation from "@/components/Dictation";
import { getTheme } from "@/lib/themes";
import { words as allWords, type Word } from "@/lib/words";

function shuffled(pool: Word[]): Word[] {
  const a = [...pool];
  for (let i = a.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
}

const ROUND = 10;

export default function Practice() {
  return (
    <Suspense fallback={<div className="wrap narrow">Loading…</div>}>
      <Round />
    </Suspense>
  );
}

function Round() {
  const theme = getTheme(useSearchParams().get("theme") ?? "");
  const words = theme ? allWords.filter((w) => w.theme === theme.id) : allWords;
  const [deck, setDeck] = useState<Word[]>(() => words.slice(0, ROUND));
  useEffect(() => {
    setDeck(shuffled(words).slice(0, ROUND));
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [theme?.id]);
  const [i, setI] = useState(0);
  const [score, setScore] = useState(0);
  const [missed, setMissed] = useState<string[]>([]);
  const [done, setDone] = useState(false);

  function restart() {
    setDeck(shuffled(words).slice(0, ROUND));
    setI(0);
    setScore(0);
    setMissed([]);
    setDone(false);
  }

  if (done) {
    return (
      <div className="wrap narrow">
        <h1>
          You spelled {score} out of {deck.length}
        </h1>
        <p className={missed.length ? "bad" : "ok"}>
          {missed.length ? `Words to review: ${missed.join(", ")}` : "Perfect spelling."}
        </p>
        <div className="row">
          <button className="primary" onClick={restart}>
            New round
          </button>
        </div>
      </div>
    );
  }

  const word = deck[i];
  return (
    <div className="wrap narrow">
      {theme && <p className="crumb">Theme: {theme.icon} {theme.title}</p>}
      <p className="muted">
        Word {i + 1} of {deck.length} · Score {score}
      </p>
      <p>Meaning: {word.meaning}</p>
      <Dictation
        word={word}
        onResult={(ok) => {
          if (ok) setScore((s) => s + 1);
          else setMissed((m) => [...m, word.word]);
        }}
        actionLabel={i === deck.length - 1 ? "See results" : "Next"}
        onNext={() => (i === deck.length - 1 ? setDone(true) : setI(i + 1))}
      />
    </div>
  );
}
