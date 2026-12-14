/**
 * generar_tira_qa_l02.mjs — Extractor QA visual obligatorio para el Video Largo L-02.
 * Extrae 24 fotogramas clave representativos de los 7 capitulos desde el MP4 maestro 1920x1080
 * usando FFmpeg -> pipe:1 -> Node fs.writeFileSync (regla anti-virtualizacion Windows)
 * y genera 3 tiras HD + 1 malla completa 6x4 para inspeccion visual.
 */

import fs from "node:fs";
import path from "node:path";
import { spawnSync } from "node:child_process";

const ROOT = process.cwd();
const MANIFEST_PATH = path.join(ROOT, "src", "largos", "l02", "l02_manifest.json");
const OUT_DIR = path.join(ROOT, "out", "largos", "l02_experimento_asch");
const VIDEO_PATH = path.join(OUT_DIR, "L02_Experimento_Asch_1920x1080.mp4");
const QA_DIR = path.join(OUT_DIR, "qa");
fs.mkdirSync(QA_DIR, { recursive: true });

function ff(args) {
  const res = spawnSync("ffmpeg", ["-y", "-hide_banner", "-loglevel", "error", ...args], {
    maxBuffer: 128 * 1024 * 1024,
  });
  if (res.status !== 0) {
    throw new Error(`FFmpeg error: ${res.stderr.toString()}`);
  }
  return res.stdout;
}

const manifest = JSON.parse(fs.readFileSync(MANIFEST_PATH, "utf8"));
const shots = manifest.shots;

// Seleccionar 24 planos distribuidos uniformemente (1 de cada 4 planos -> cubre los 7 capitulos y los 7 sets 3D)
const picked = [];
for (let i = 0; i < shots.length; i += 4) {
  picked.push(shots[i]);
}
while (picked.length > 24) picked.pop();

const frameFiles = [];
for (let idx = 0; idx < picked.length; idx++) {
  const s = picked[idx];
  const t = Math.min(manifest.totalDurSec - 0.3, s.startSec + s.durSec * 0.48);
  const outPng = path.join(QA_DIR, `sample_${String(idx + 1).padStart(2, "0")}_${s.id}.png`);
  const buf = ff([
    "-ss",
    t.toFixed(2),
    "-i",
    VIDEO_PATH,
    "-frames:v",
    "1",
    "-vf",
    "scale=640:360",
    "-f",
    "image2pipe",
    "-vcodec",
    "png",
    "pipe:1",
  ]);
  fs.writeFileSync(outPng, buf);
  frameFiles.push(outPng);
}

function makeGrid(files, cols, rows, outName) {
  const args = [];
  for (const f of files) args.push("-i", f);
  const filters = [];
  const rowLabels = [];
  for (let r = 0; r < rows; r++) {
    const rowInputs = [];
    for (let c = 0; c < cols; c++) {
      rowInputs.push(`[${r * cols + c}:v]`);
    }
    filters.push(`${rowInputs.join("")}hstack=inputs=${cols}[r${r}]`);
    rowLabels.push(`[r${r}]`);
  }
  filters.push(`${rowLabels.join("")}vstack=inputs=${rows}[out]`);
  args.push(
    "-filter_complex",
    filters.join(";"),
    "-map",
    "[out]",
    "-frames:v",
    "1",
    "-f",
    "image2pipe",
    "-vcodec",
    "png",
    "pipe:1",
  );
  fs.writeFileSync(path.join(QA_DIR, outName), ff(args));
}

// 3 hojas de 4x2 (8 planos cada una -> ultra legibles en read_file!)
makeGrid(frameFiles.slice(0, 8), 4, 2, "qa_l02_bloque1_prologo_cap1.png");
makeGrid(frameFiles.slice(8, 16), 4, 2, "qa_l02_bloque2_cap2_cap4.png");
makeGrid(frameFiles.slice(16, 24), 4, 2, "qa_l02_bloque3_cap4_cap6.png");
makeGrid(frameFiles, 6, 4, "tira_fotogramas_l02.png");

// Limpiar muestras individuales sueltas para dejar qa/ ligero
for (const f of frameFiles) fs.unlinkSync(f);

console.log("OK QA Visual L-02 generado en disco real:");
console.log(" -", path.join(QA_DIR, "qa_l02_bloque1_prologo_cap1.png"));
console.log(" -", path.join(QA_DIR, "qa_l02_bloque2_cap2_cap4.png"));
console.log(" -", path.join(QA_DIR, "qa_l02_bloque3_cap4_cap6.png"));
console.log(" -", path.join(QA_DIR, "tira_fotogramas_l02.png"));
