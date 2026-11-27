// Downloads the generated voice clips and merges each one into the matching MP4.
//
//   npm run add-voice
//
// Needs Node 18+ and ffmpeg on your PATH. Safe to run more than once.
import { execFileSync } from "node:child_process";
import { existsSync, mkdirSync, readFileSync, renameSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const urls = JSON.parse(readFileSync(join(root, "data", "voice-urls.json"), "utf8"));
const audioDir = join(root, "public", "audio");
const videoDir = join(root, "public", "videos");
mkdirSync(audioDir, { recursive: true });

function hasFfmpeg() {
  try {
    execFileSync("ffmpeg", ["-version"], { stdio: "ignore" });
    return true;
  } catch {
    return false;
  }
}

const ffmpeg = hasFfmpeg();
if (!ffmpeg) {
  console.log("ffmpeg not found: clips are downloaded for the app, but the MP4s stay silent.");
}

let ok = 0;
const failed = [];

for (const [slug, url] of Object.entries(urls)) {
  try {
    const wav = join(audioDir, `${slug}.wav`);
    if (!existsSync(wav)) {
      const res = await fetch(url);
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      writeFileSync(wav, Buffer.from(await res.arrayBuffer()));
    }
    if (ffmpeg) {
      const mp4 = join(videoDir, `${slug}.mp4`);
      const tmp = join(videoDir, `${slug}.tmp.mp4`);
      execFileSync(
        "ffmpeg",
        ["-y", "-loglevel", "error", "-i", mp4, "-i", wav,
         "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-b:a", "128k", tmp],
        { stdio: "inherit" },
      );
      renameSync(tmp, mp4);
    }
    ok++;
    console.log(`ok  ${slug}`);
  } catch (err) {
    failed.push(slug);
    console.log(`fail ${slug}: ${err.message}`);
  }
}

console.log(`\n${ok} of ${Object.keys(urls).length} words done.`);
if (failed.length) console.log(`Failed: ${failed.join(", ")} (run the command again later)`);
