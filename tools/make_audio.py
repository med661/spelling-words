"""Pre-render audio with Kokoro (open-source neural TTS) so playback does not
depend on the visitor's browser speech engine (unreliable on iOS Safari).

Spelling clips use macOS `say`; words and sentences use Kokoro.
Writes public/audio/{word,spell,sentence}/<slug>.mp3. Skips existing files;
pass --all to redo everything, --shard i/n to run one slice of the words.

Run with a Python 3.10+ that has `kokoro-onnx` and `soundfile` installed:
  python tools/make_audio.py --model kokoro.onnx --voices voices.bin [--all]
Model files: github.com/thewh1teagle/kokoro-onnx/releases (model-files-v1.0).
"""
import argparse, json, subprocess, tempfile
from pathlib import Path

import numpy as np
import soundfile as sf
from kokoro_onnx import Kokoro

ap = argparse.ArgumentParser()
ap.add_argument("--model", required=True)
ap.add_argument("--voices", required=True)
ap.add_argument("--voice", default="am_michael")
ap.add_argument("--all", action="store_true")
ap.add_argument("--spell-only", action="store_true", help="only (re)build the spelling clips")
ap.add_argument("--shard", default="0/1")
args = ap.parse_args()

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "public" / "audio"
LANG = "en-us"
SR = 24000
tmp = Path(tempfile.mkdtemp())
shard, shards = (int(x) for x in args.shard.split("/"))

LETTER_NAMES = {
    "a": "ay", "b": "bee", "c": "see", "d": "dee", "e": "ee", "f": "eff", "g": "jee",
    "h": "aitch", "i": "eye", "j": "jay", "k": "kay", "l": "el", "m": "em", "n": "en",
    "o": "oh", "p": "pee", "q": "cue", "r": "are", "s": "ess", "t": "tee", "u": "you",
    "v": "vee", "w": "double you", "x": "ex", "y": "why", "z": "zee",
}

kokoro = Kokoro(args.model, args.voices)


def speak(text, speed):
    audio, _ = kokoro.create(text, voice=args.voice, speed=speed, lang=LANG)
    return audio


def trim(audio, pad=0.04, threshold=0.01):
    idx = np.where(np.abs(audio) > threshold)[0]
    if len(idx) == 0:
        return audio
    p = int(SR * pad)
    return audio[max(idx[0] - p, 0): idx[-1] + p]


def write_mp3(audio, mp3):
    mp3.parent.mkdir(parents=True, exist_ok=True)
    wav = tmp / "x.wav"
    sf.write(wav, audio, SR)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav), "-ac", "1",
                    "-b:a", "56k", str(mp3)], check=True)


# Spelling uses the macOS `say` voice (Samantha): it reads "h, o, u, s, e" with a
# natural list rhythm, which sounded better than Kokoro reading single letters.
SAY_LETTERS = {"a": "ay", "i": "eye"}


def spell_mp3(word, mp3):
    mp3.parent.mkdir(parents=True, exist_ok=True)
    text = ", ".join(SAY_LETTERS.get(c, c) for c in word.lower() if c.isalpha())
    wav = tmp / f"spell_{shard}.wav"
    subprocess.run(["say", "-v", "Samantha", "-r", "130", "-o", str(wav),
                    "--data-format=LEI16@22050", text], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav), "-ac", "1",
                    "-b:a", "56k", str(mp3)], check=True)


words = json.loads((ROOT / "data" / "words.json").read_text())
mine = [w for i, w in enumerate(words) if i % shards == shard]

for n, w in enumerate(mine, 1):
    slug = w["slug"]
    wm, sm, em = (OUT / k / f"{slug}.mp3" for k in ("word", "spell", "sentence"))
    if args.all or args.spell_only or not sm.exists():
        spell_mp3(w["word"], sm)
    if args.spell_only:
        continue
    if args.all or not wm.exists():
        write_mp3(trim(speak(w["word"], 0.9)), wm)
    if args.all or not em.exists():
        write_mp3(trim(speak(w["example"], 0.95)), em)
    if n % 50 == 0 or n == len(mine):
        print(f"shard {shard}: {n} / {len(mine)}", flush=True)
