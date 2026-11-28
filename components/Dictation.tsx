"use client";

import { useEffect, useState } from "react";
import type { Word } from "@/lib/words";
import { playSpelling, playVoice, playWord, stopSpeech } from "@/lib/speech";

type Props = {
  word: Word;
  onResult?: (correct: boolean) => void;
  actionLabel?: string;
  onNext?: () => void;
};

export default function Dictation({ word, onResult, onNext, actionLabel }: Props) {
  const [answer, setAnswer] = useState("");
  const [state, setState] = useState<"idle" | "right" | "wrong">("idle");
  const [shown, setShown] = useState(false);

  useEffect(() => {
    setAnswer("");
    setState("idle");
    setShown(false);
    return () => stopSpeech();
  }, [word.slug]);

  function check() {
    const a = answer.trim().toLowerCase();
    if (!a || state !== "idle") return;
    const ok = a === word.slug;
    setState(ok ? "right" : "wrong");
    onResult?.(ok);
  }

  return (
    <section className="card">
      <h2>Write the word</h2>
      <div className="row">
        <button onClick={() => playWord(word.slug, word.word)}>Play the word</button>
        <button onClick={() => playSpelling(word.slug, word.word)}>Play the spelling</button>
        {word.clip && (
          <button onClick={() => playVoice(word.slug, word.word)}>Play voice clip</button>
        )}
      </div>
      <input
        value={answer}
        onChange={(e) => setAnswer(e.target.value)}
        onKeyDown={(e) => e.key === "Enter" && check()}
        placeholder="Type the word (capital or small, both OK)"
        autoCapitalize="none"
        autoCorrect="off"
        spellCheck={false}
        disabled={state !== "idle"}
        aria-label="Your answer"
      />
      <div className="row">
        <button className="primary" onClick={check} disabled={state !== "idle"}>
          Check
        </button>
        <button onClick={() => setShown(true)}>Show letters</button>
        {state !== "idle" && onNext && (
          <button className="primary" onClick={onNext}>
            {actionLabel ?? "Next"}
          </button>
        )}
      </div>
      {shown && <p className="hint">{word.word.toLowerCase().split("").join(" - ")}</p>}
      {state === "right" && <p className="ok">Correct: {word.word}</p>}
      {state !== "idle" && <p className="muted">Example: {word.example}</p>}
      {state === "wrong" && (
        <p className="bad">
          Not quite. You wrote &quot;{answer.trim().toLowerCase()}&quot;. Correct:{" "}
          {word.word.toLowerCase().split("").join(" - ")} ({word.tip})
        </p>
      )}
    </section>
  );
}
