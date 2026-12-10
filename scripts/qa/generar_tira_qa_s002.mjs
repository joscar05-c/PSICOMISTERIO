/**
 * generar_tira_qa_s002.mjs — Extrae la tira de 14 fotogramas QA de S-002
 * + la placa de verificacion del BUCLE VISUAL (ultimo frame vs frame 0 lado a lado).
 * REGLA CRITICA: ffmpeg escribe a pipe:1 y Node.js guarda directamente al disco real.
 */

import { execFileSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";

const ROOT = "C:\\laragon\\www\\PSICOMISTERIO";
const MANIFEST_PATH = path.join(ROOT, "src", "shorts", "s002", "s002_manifest.json");
const FINAL_MP4 = path.join(ROOT, "out", "shorts", "s002_frases_obediencia", "S002_Frases_Obediencia_1080x1920.mp4");
const QA_DIR = path.join(ROOT, "out", "shorts", "s002_frases_obediencia", "qa");
fs.mkdirSync(QA_DIR, { recursive: true });

function ffmpegPngToDisk(args, outPath) {
  const buf = execFileSync(
    "ffmpeg",
    ["-loglevel", "error", ...args, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "pipe:1"],
    { maxBuffer: 50 * 1024 * 1024 }
  );
  fs.writeFileSync(outPath, buf);
}

const manifest = JSON.parse(fs.readFileSync(MANIFEST_PATH, "utf8"));
const frames = [];

for (let i = 0; i < manifest.shots.length; i++) {
  const s = manifest.shots[i];
  const midSec = (s.startSec + s.endSec) / 2.0;
  const outPng = path.join(QA_DIR, `shot_${String(i + 1).padStart(2, "0")}_${s.id}.png`);
  ffmpegPngToDisk(["-ss", midSec.toFixed(3), "-i", FINAL_MP4, "-vf", "scale=360:640"], outPng);
  frames.push(outPng);
}

const strip1 = path.join(QA_DIR, "qa_strip_act1_shots_01_07.png");
const strip2 = path.join(QA_DIR, "qa_strip_act2_3_shots_08_14.png");
const gridAll = path.join(QA_DIR, "tira_fotogramas_s002.png");

ffmpegPngToDisk([...frames.slice(0, 7).flatMap((f) => ["-i", f]), "-filter_complex", "hstack=inputs=7"], strip1);
ffmpegPngToDisk([...frames.slice(7, 14).flatMap((f) => ["-i", f]), "-filter_complex", "hstack=inputs=7"], strip2);
ffmpegPngToDisk(["-i", strip1, "-i", strip2, "-filter_complex", "vstack=inputs=2"], gridAll);

// Verificacion de BUCLE VISUAL: Ultimo frame del video (izquierda) vs Frame 0 (derecha)
const lastSec = Math.max(0, manifest.totalDurSec - 0.05);
const fFirst = path.join(QA_DIR, "_loop_frame_0000.png");
const fLast = path.join(QA_DIR, "_loop_frame_last.png");
const loopCompare = path.join(QA_DIR, "verificacion_bucle_14_vs_01.png");

ffmpegPngToDisk(["-ss", "0.000", "-i", FINAL_MP4, "-vf", "scale=540:960"], fFirst);
ffmpegPngToDisk(["-ss", lastSec.toFixed(3), "-i", FINAL_MP4, "-vf", "scale=540:960"], fLast);
ffmpegPngToDisk(["-i", fLast, "-i", fFirst, "-filter_complex", "hstack=inputs=2"], loopCompare);
fs.unlinkSync(fFirst);
fs.unlinkSync(fLast);

console.log(`OK QA Visual S-002 generado en disco real:`);
console.log(` - ${gridAll} (7x2 = 14 planos)`);
console.log(` - ${strip1}`);
console.log(` - ${strip2}`);
console.log(` - ${loopCompare} (Bucle exacto: Ultimo frame -> Frame 0)`);
