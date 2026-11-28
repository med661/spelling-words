const LETTER_NAMES: Record<string, string> = {
  a: "ay",
  e: "ee",
  i: "eye",
  o: "oh",
  u: "you",
};

let token = 0;
let player: HTMLAudioElement | null = null;

function canSpeak(): boolean {
  return typeof window !== "undefined" && "speechSynthesis" in window;
}

export function stopSpeech(): void {
  token++;
  player?.pause();
  if (!canSpeak()) return;
  const synth = window.speechSynthesis;
  // iOS Safari drops the next utterance if cancel() runs right before speak().
  if (synth.speaking || synth.pending) synth.cancel();
}

let cachedVoice: SpeechSynthesisVoice | null = null;

function pickVoice(): SpeechSynthesisVoice | null {
  if (cachedVoice) return cachedVoice;
  const voices = window.speechSynthesis.getVoices();
  cachedVoice =
    voices.find((v) => v.lang === "en-US" && v.localService) ??
    voices.find((v) => v.lang === "en-US") ??
    voices.find((v) => v.lang.startsWith("en")) ??
    null;
  return cachedVoice;
}

if (typeof window !== "undefined" && "speechSynthesis" in window) {
  window.speechSynthesis.addEventListener("voiceschanged", () => {
    cachedVoice = null;
  });
}

function say(text: string, rate: number): Promise<void> {
  return new Promise((resolve) => {
    const synth = window.speechSynthesis;
    const u = new SpeechSynthesisUtterance(text);
    u.lang = "en-US";
    const voice = pickVoice();
    if (voice) u.voice = voice;
    u.rate = rate;
    // iOS sometimes never fires onend; do not hang the spelling loop.
    const timer = setTimeout(resolve, 1500 + text.length * 120);
    const done = () => {
      clearTimeout(timer);
      resolve();
    };
    u.onend = done;
    u.onerror = done;
    if (synth.paused) synth.resume();
    synth.speak(u);
  });
}

export async function speakWord(word: string): Promise<void> {
  if (!canSpeak()) return;
  stopSpeech();
  await say(word, 0.8);
}

export async function speakSpelling(word: string): Promise<void> {
  if (!canSpeak()) return;
  stopSpeech();
  const mine = token;
  for (const ch of word.toLowerCase()) {
    if (mine !== token) return;
    await say(LETTER_NAMES[ch] ?? ch.toUpperCase(), 0.6);
    await new Promise((r) => setTimeout(r, 250));
  }
}

// Plays /audio/<slug>.wav when the file exists (voiced words), otherwise
// falls back to the browser voice: word, spelling, word.
export async function playVoice(slug: string, word: string): Promise<void> {
  stopSpeech();
  const played = await new Promise<boolean>((resolve) => {
    const audio = new Audio(`/audio/${slug}.wav`);
    audio.onerror = () => resolve(false);
    audio.onended = () => resolve(true);
    audio.play().catch(() => resolve(false));
  });
  if (played) return;
  const mine = token;
  await speakWord(word);
  if (mine !== token) return;
  await new Promise((r) => setTimeout(r, 400));
  await speakSpelling(word);
}

// Recorded clips (tools/make_audio.py) play through a single reused <audio>
// element, which iOS allows when started from a tap. If the file is missing or
// blocked, fall back to the browser voice.
function playClip(kind: "word" | "spell" | "sentence", slug: string, fallback: () => Promise<void>): void {
  stopSpeech();
  if (typeof Audio === "undefined") {
    void fallback();
    return;
  }
  if (!player) player = new Audio();
  const a = player;
  a.onerror = () => void fallback();
  a.src = `/audio/${kind}/${slug}.mp3`;
  a.play().catch(() => void fallback());
}

export const playWord = (slug: string, word: string) => playClip("word", slug, () => speakWord(word));
export const playSpelling = (slug: string, word: string) => playClip("spell", slug, () => speakSpelling(word));
export const playSentence = (slug: string, sentence: string) => playClip("sentence", slug, () => speakWord(sentence));
