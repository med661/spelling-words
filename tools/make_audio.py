"""Pre-render audio with macOS `say` so playback does not depend on the
visitor's browser speech engine (unreliable on iOS Safari).

Writes public/audio/{word,spell,sentence}/<slug>.mp3. Skips existing files;
pass --all to redo everything.
"""
import json, subprocess, sys, tempfile, wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "public" / "audio"
VOICE = "Samantha"
RATE = 22050
LETTERS = {"a": "ay", "e": "ee", "i": "eye", "o": "oh", "u": "you"}
FORCE = "--all" in sys.argv
FORCE_SPELL = FORCE or "--spell" in sys.argv
tmp = Path(tempfile.mkdtemp())


def say_wav(text, path, wpm=170):
    subprocess.run(["say", "-v", VOICE, "-r", str(wpm), "-o", str(path),
                    f"--data-format=LEI16@{RATE}", text], check=True)


def to_mp3(wav, mp3):
    mp3.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav), "-ac", "1",
                    "-b:a", "48k", str(mp3)], check=True)


def read_pcm(path):
    with wave.open(str(path)) as w:
        return w.readframes(w.getnframes())


def write_pcm(path, pcm):
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE)
        w.writeframes(pcm)


words = json.loads((ROOT / "data" / "words.json").read_text())

# one clip per letter, reused for every spelling
letter_pcm = {}
for ch in "abcdefghijklmnopqrstuvwxyz":
    p = tmp / f"letter_{ch}.wav"
    say_wav(LETTERS.get(ch, ch.upper()), p, 140)
    # trim the silence `say` leaves around each letter
    q = tmp / f"letter_{ch}_t.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(p), "-af",
                    "silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
                    "silenceremove=start_periods=1:start_threshold=-45dB,areverse",
                    str(q)], check=True)
    letter_pcm[ch] = read_pcm(q)
gap = b"\x00\x00" * int(RATE * 0.45)


def build(w):
    slug, word = w["slug"], w["word"]
    jobs = []
    wm = OUT / "word" / f"{slug}.mp3"
    if FORCE or not wm.exists():
        t = tmp / f"{slug}_w.wav"; say_wav(word, t, 150); to_mp3(t, wm)
    sm = OUT / "spell" / f"{slug}.mp3"
    if FORCE_SPELL or not sm.exists():
        pcm = b"".join(letter_pcm[c] + gap for c in word.lower() if c in letter_pcm)
        t = tmp / f"{slug}_s.wav"; write_pcm(t, pcm); to_mp3(t, sm)
    em = OUT / "sentence" / f"{slug}.mp3"
    if FORCE or not em.exists():
        t = tmp / f"{slug}_e.wav"; say_wav(w["example"], t, 165); to_mp3(t, em)


with ThreadPoolExecutor(6) as ex:
    for i, _ in enumerate(ex.map(build, words), 1):
        if i % 100 == 0 or i == len(words):
            print(f"{i} / {len(words)}", flush=True)
