"use client";

import { playSentence } from "@/lib/speech";

function highlight(sentence: string, word: string) {
  const w = word.toLowerCase();
  const lower = sentence.toLowerCase();
  // Fall back to the stem for forms like category / categories.
  let at = lower.indexOf(w);
  let len = w.length;
  if (at === -1) {
    len = Math.max(3, w.length - 1);
    at = lower.indexOf(w.slice(0, len));
  }
  if (at === -1) return sentence;
  let end = at + len;
  while (end < sentence.length && /[a-z]/i.test(sentence[end])) end++;
  return (
    <>
      {sentence.slice(0, at)}
      <mark>{sentence.slice(at, end)}</mark>
      {sentence.slice(end)}
    </>
  );
}

export default function Example({ word, slug, sentence }: { word: string; slug: string; sentence: string }) {
  return (
    <section className="example" aria-label="Example sentence">
      <h2>See it in a sentence</h2>
      <p className="sentence">{highlight(sentence, word)}</p>
      <button onClick={() => playSentence(slug, sentence)}>Play the sentence</button>
    </section>
  );
}
