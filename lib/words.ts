import data from "@/data/words.json";
import type { ThemeId } from "@/lib/themes";

export type Word = {
  word: string;
  slug: string;
  meaning: string;
  pron: string;
  tip: string;
  /** In the A / E / I trouble-word set (the 30 words planned for a real voice). */
  voiced: boolean;
  /** A generated voice clip exists for this word (see data/voice-urls.json). */
  clip: boolean;
  theme: ThemeId;
  /** An example sentence that uses the word. */
  example: string;
};

export const words = data as Word[];

export function getWord(slug: string): { word: Word; index: number } | null {
  const index = words.findIndex((w) => w.slug === slug);
  return index === -1 ? null : { word: words[index], index };
}
