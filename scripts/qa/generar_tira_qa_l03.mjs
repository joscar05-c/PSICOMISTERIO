/**
 * generar_tira_qa_l03.mjs — Genera 4 hojas de contacto QA (3x3 cada una = 36 muestras
 * repartidas por los 72 planos y 7 mundos 3D) del documental L-03 usando hstack+vstack
 * en FFmpeg 9.1 (disco real via pipe:1 -> fs.writeFileSync).
 */

import fs from "node:fs";
import path from "node:path";
import { spawnSync } from "node:child_process";

const ROOT = process.cwd();
const MANIFEST_PATH = path.join(ROOT, "src", "largos", "l03", "l03_manifest.json");
const OUT_DIR = path.join(ROOT, "out", "largos", "l03_7_bugs_cerebro");
const VIDEO_PATH = path.join(OUT_DIR, "L03_7_Bugs_Cerebro_1920x1080.mp4");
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
const shots = manifest.shots;

// 36 muestras uniformes (1 de cada 2 planos -> 4 hojas de 3x3)
const picked = shots.filter((_, idx) => idx % 2 === 0).slice(0, 36);
const tmpPngs = [];

for (let i = 0; i < picked.length; i++) {
  const s = picked[i];
  const t = Math.min(manifest.totalDurSec - 0.25, s.startSec + s.durSec * 0.5);
  const p = path.join(QA_DIR, `_tmp_${String(i + 1).padStart(2, "0")}.png`);
  fs.writeFileSync(
    p,
    ff(["-ss", t.toFixed(2), "-i", VIDEO_PATH, "-frames:v", "1", "-vf", "scale=480:270", "-f", "image2pipe", "-vcodec", "png", "pipe:1"]),
  );
  tmpPngs.push(p);
}

for (let sheet = 0; sheet < 4; sheet++) {
  const group = tmpPngs.slice(sheet * 9, sheet * 9 + 9);
  const args = [];
  for (const f of group) args.push("-i", f);
  const filter =
    "[0:v][1:v][2:v]hstack=inputs=3[r0];[3:v][4:v][5:v]hstack=inputs=3[r1];[6:v][7:v][8:v]hstack=inputs=3[r2];[r0][r1][r2]vstack=inputs=3";
  args.push("-filter_complex", filter, "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "pipe:1");
  const outName = `qa_sheet_${sheet + 1}_de_4.png`;
  fs.writeFileSync(path.join(QA_DIR, outName), ff(args));
  console.log("OK", path.join(QA_DIR, outName));
}

for (const p of tmpPngs) fs.unlinkSync(p);
console.log("OK 4 hojas QA de L-03 generadas en disco real.");
