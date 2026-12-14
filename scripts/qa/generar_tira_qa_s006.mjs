/**
 * generar_tira_qa_s006.mjs — Extractor QA visual obligatorio + verificacion de bucle (14 -> 01)
 * para el Short S-006 (Experimento de Asch: 7 Actores).
 * Escribe SIEMPRE desde Node.js (ffmpeg -> pipe:1 -> fs.writeFileSync).
 */

import fs from "node:fs";
import path from "node:path";
import { spawnSync } from "node:child_process";

const ROOT = process.cwd();
const MANIFEST_PATH = path.join(ROOT, "src", "shorts", "s006", "s006_manifest.json");
const OUT_DIR = path.join(ROOT, "out", "shorts", "s006_asch_7actores");
const VIDEO_PATH = path.join(OUT_DIR, "S006_Asch_7Actores_1080x1920.mp4");
const QA_DIR = path.join(OUT_DIR, "qa");
fs.mkdirSync(QA_DIR, { recursive: true });

function ff(args) {
  const res = spawnSync("ffmpeg", ["-y", "-hide_banner", "-loglevel", "error", ...args], {
    maxBuffer: 128 * 1024 * 1024,
  });
  if (res.status !== 0) throw new Error(res.stderr.toString());
  return res.stdout;
}

const manifest = JSON.parse(fs.readFileSync(MANIFEST_PATH, "utf8"));
const shotImgs = [];

for (let i = 0; i < manifest.shots.length; i++) {
  const s = manifest.shots[i];
  const t = Math.min(manifest.totalDurSec - 0.15, s.startSec + s.durSec * 0.5);
  const outPng = path.join(QA_DIR, `shot_${String(i + 1).padStart(2, "0")}_${s.id}.png`);
  fs.writeFileSync(
    outPng,
    ff(["-ss", t.toFixed(2), "-i", VIDEO_PATH, "-frames:v", "1", "-vf", "scale=360:640", "-f", "image2pipe", "-vcodec", "png", "pipe:1"]),
  );
  shotImgs.push(outPng);
}

function stackRow(files, outName) {
  const args = [];
  for (const f of files) args.push("-i", f);
  args.push("-filter_complex", `hstack=inputs=${files.length}`, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "pipe:1");
  fs.writeFileSync(path.join(QA_DIR, outName), ff(args));
}

stackRow(shotImgs.slice(0, 7), "qa_strip_act1_shots_01_07.png");
stackRow(shotImgs.slice(7, 14), "qa_strip_act2_3_shots_08_14.png");

// Malla completa 7x2
fs.writeFileSync(
  path.join(QA_DIR, "tira_fotogramas_s006.png"),
  ff([
    "-i", path.join(QA_DIR, "qa_strip_act1_shots_01_07.png"),
    "-i", path.join(QA_DIR, "qa_strip_act2_3_shots_08_14.png"),
    "-filter_complex", "vstack=inputs=2",
    "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "pipe:1",
  ]),
);

// Verificacion exacta de bucle: ultimo fotograma (Shot 14) vs primer fotograma (Shot 01)
const lastF = path.join(QA_DIR, "_loop_last.png");
const firstF = path.join(QA_DIR, "_loop_first.png");
fs.writeFileSync(lastF, ff(["-sseof", "-0.06", "-i", VIDEO_PATH, "-frames:v", "1", "-vf", "scale=540:960", "-f", "image2pipe", "-vcodec", "png", "pipe:1"]));
fs.writeFileSync(firstF, ff(["-i", VIDEO_PATH, "-frames:v", "1", "-vf", "scale=540:960", "-f", "image2pipe", "-vcodec", "png", "pipe:1"]));
fs.writeFileSync(
  path.join(QA_DIR, "verificacion_bucle_14_vs_01.png"),
  ff(["-i", lastF, "-i", firstF, "-filter_complex", "hstack=inputs=2", "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "pipe:1"]),
);
fs.unlinkSync(lastF);
fs.unlinkSync(firstF);

console.log("OK QA Visual S-006 generado en disco real:");
console.log(" -", path.join(QA_DIR, "tira_fotogramas_s006.png"));
console.log(" -", path.join(QA_DIR, "qa_strip_act1_shots_01_07.png"));
console.log(" -", path.join(QA_DIR, "qa_strip_act2_3_shots_08_14.png"));
console.log(" -", path.join(QA_DIR, "verificacion_bucle_14_vs_01.png"));
