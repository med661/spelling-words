import Link from "next/link";
import { notFound } from "next/navigation";
import Dictation from "@/components/Dictation";
import Example from "@/components/Example";
import { getTheme } from "@/lib/themes";
import { getWord, words } from "@/lib/words";

export function generateStaticParams() {
  return words.map((w) => ({ slug: w.slug }));
}

const VOWELS = new Set("aeiou");

export default async function WordPage({ params }: { params: Promise<{ slug: string }> }) {
  const { slug } = await params;
  const found = getWord(slug);
  if (!found) notFound();
  const { word, index } = found;
  const prev = words[index - 1];
  const next = words[index + 1];

  const theme = getTheme(word.theme);

  return (
    <div className="wrap narrow">
      <p className="muted">
        Word {index + 1} of {words.length}
        {theme && <> · <Link href={`/themes/${theme.id}`}>{theme.icon} {theme.title}</Link></>}
      </p>
      <h1>{word.word}</h1>
      <p className="pron">{word.pron}</p>
      <p>{word.meaning}</p>
      <p className="letters" aria-label={`Letters: ${word.word.split("").join(", ")}`}>
        {word.word
          .toLowerCase()
          .split("")
          .map((ch, i) => (
            <span key={i} className={VOWELS.has(ch) ? "v" : ""}>
              {ch}
            </span>
          ))}
      </p>
      <p className="tip">Tip: {word.tip}</p>

      <Example word={word.word} slug={word.slug} sentence={word.example} />

      <video
        className="video"
        src={`/videos/${word.slug}.mp4`}
        controls
        playsInline
        preload="metadata"
      />

      <Dictation word={word} />

      <div className="row between">
        {prev ? <Link className="btn" href={`/word/${prev.slug}`}>Previous: {prev.word}</Link> : <span />}
        {next ? <Link className="btn" href={`/word/${next.slug}`}>Next: {next.word}</Link> : <span />}
      </div>
    </div>
  );
}
