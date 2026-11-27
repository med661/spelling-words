# Spelling Words (100 words, IELTS A / E / I practice)

A Next.js 15 app with 100 spelling words. Each word has its own animated MP4 (`public/videos/<slug>.mp4`), a dictation box and a 10-word practice mode. Capital and small letters are both accepted.

## Run it

```bash
npm install
npm run dev        # http://localhost:3000
npm run build && npm start
```

## Voice

The MP4s are silent until you add the voice clips (step below). In the app, the buttons "Play the word" and "Play the spelling" use your browser's built-in voice for every word.

26 of the 30 A / E / I trouble words have a generated voice clip:
receive, height, weight, tired, diet, quiet, piece, field, friend, ceiling, eight, foreign, society, patient, variety, relief, shield, deceive, leisure, seize, freight, eighty, species, either, headache, achieve.

These four have no clip and use the browser voice: believe, science, neighbour, mischief.
The other 70 words also use the browser voice.

### Add the voice to the MP4s

```bash
npm run add-voice
```

This downloads each clip to `public/audio/<slug>.wav` and merges it into `public/videos/<slug>.mp4`. It needs Node 18+ and ffmpeg on your PATH. Without ffmpeg it still downloads the clips, so the "Play voice clip" button works. It is safe to run again. The download links come from `data/voice-urls.json` and may expire; if a download fails, the script lists the failed words.

## Re-render the videos

```bash
python3 tools/render_videos.py
```

Needs ffmpeg with `drawtext` and the DejaVu Sans fonts. Words live in `data/words.json`.

## Structure

- `data/words.json`: the 100 words (meaning, pronunciation, tip, `voiced`, `clip`)
- `data/voice-urls.json`: voice clip links for the 26 words
- `app/`: pages (home, `/word/[slug]`, `/practice`)
- `components/Dictation.tsx`: listen, type, check
- `lib/speech.ts`: voice clip first, browser voice as fallback
- `scripts/add-voice.mjs`, `tools/render_videos.py`
