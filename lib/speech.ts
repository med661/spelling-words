const LETTER_NAMES: Record<string, string> = {
  a: "ay",
  e: "ee",
  i: "eye",
  o: "oh",
  u: "you",
};

let token = 0;

function canSpeak(): boolean {
  return typeof window !== "undefined" && "speechSynthesis" in window;
}

export function stopSpeech(): void {
  token++;
  if (canSpeak()) window.speechSynthesis.cancel();
}

function say(text: string, rate: number): Promise<void> {
  return new Promise((resolve) => {
    const u = new SpeechSynthesisUtterance(text);
    u.lang = "en-US";
    u.rate = rate;
    u.onend = () => resolve();
    u.onerror = () => resolve();
    window.speechSynthesis.speak(u);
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
