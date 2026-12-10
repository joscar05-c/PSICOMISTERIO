/**
 * generar_s001_audio.mjs — Produce el paquete completo de audio + manifiesto sincronizado
 * para el Short 3D S-001 ("40 psiquiatras apostaron menos del 1%... pero el 65% apretó la descarga máxima").
 *
 * REGLA CRITICA: Todo se escribe a disco real desde Node.js (nunca desde python.exe).
 * Voz oficial: es-ES-AlvaroNeural (rate="+6%", pitch="-2Hz", boundary="WordBoundary").
 */

import { execFileSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { synthesizeToDisk } from "./tts_engine.mjs";
import {
  generateDarkAmbientBgm,
  generateDingClinical,
  generateElectricalHum,
  generateHeartbeat,
  generateSubBoom,
  generateSwitchClick,
  generateWhooshDark,
} from "./sound_designer.mjs";

const ROOT = "C:\\laragon\\www\\PSICOMISTERIO";
const AUDIO_DIR = path.join(ROOT, "public", "audio", "s001");
const BEATS_DIR = path.join(AUDIO_DIR, "beats");
const SFX_DIR = path.join(AUDIO_DIR, "sfx");
const MANIFEST_PATH = path.join(ROOT, "src", "shorts", "s001", "s001_manifest.json");

for (const d of [AUDIO_DIR, BEATS_DIR, SFX_DIR, path.dirname(MANIFEST_PATH)]) {
  fs.mkdirSync(d, { recursive: true });
}

const VOICE = "es-ES-AlvaroNeural";
const RATE = "+6%";
const PITCH = "-2Hz";

// 14 planos distintos (2.4s - 4.0s cada uno) — 3 actos de alta retencion, cierre directo a L-01
const BEATS = [
  {
    id: "01_hook_boton450v",
    act: 1,
    text: "Cuarenta psiquiatras juraron que menos del uno por ciento llegaría al final.",
    hudTag: "EXPEDIENTE #01 · YALE 1961",
    hudMetric: { label: "PREDICCIÓN PSIQUIATRAS", value: "< 1%", color: "cyan" },
    sfx: [
      { file: "sub_boom.wav", offsetSec: 0.0, volume: 0.55 },
      { file: "electrical_hum.wav", offsetSec: 0.15, volume: 0.24 },
    ],
    pauseAfter: 0.08,
  },
  {
    id: "02_grafica_1_vs_65",
    act: 1,
    text: "Se equivocaron por sesenta y cuatro puntos.",
    hudTag: "PREDICCIÓN VS REALIDAD",
    hudMetric: { label: "DESCARGA MÁXIMA", value: "65%", color: "red" },
    sfx: [
      { file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.42 },
      { file: "sub_boom.wav", offsetSec: 0.35, volume: 0.58 },
    ],
    pauseAfter: 0.10,
  },
  {
    id: "03_yale_1961_wide",
    act: 1,
    text: "Yale, mil novecientos sesenta y uno, experimento de Stanley Milgram.",
    hudTag: "ARCHIVO CLÍNICO · 1961",
    hudMetric: { label: "SUJETOS EVALUADOS", value: "40", color: "amber" },
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.05, volume: 0.35 }],
    pauseAfter: 0.09,
  },
  {
    id: "04_consola_voltios",
    act: 1,
    text: "Treinta palancas frente a ellos, de quince a cuatrocientos cincuenta voltios.",
    hudTag: "GENERADOR DE DESCARGAS",
    hudMetric: { label: "RANGO VOLTAJE", value: "15V → 450V", color: "amber" },
    sfx: [{ file: "switch_cascade.wav", offsetSec: 0.2, volume: 0.48 }],
    pauseAfter: 0.08,
  },
  {
    id: "05_sujeto_closeup",
    act: 1,
    text: "Cada error del alumno subía la descarga eléctrica.",
    hudTag: "FASE 1 · ESCALADA",
    hudMetric: { label: "VOLTAJE ACTUAL", value: "135V", color: "amber" },
    sfx: [
      { file: "switch_click.wav", offsetSec: 0.05, volume: 0.42 },
      { file: "heartbeat.wav", offsetSec: 0.45, volume: 0.48 },
    ],
    pauseAfter: 0.08,
  },
  {
    id: "06_silueta_vidrio",
    act: 1,
    text: "Al pasar ciento cincuenta voltios, gritaba pidiendo parar.",
    hudTag: "SALA CONTIGUA · ALERTA",
    hudMetric: { label: "PUNTO DE RUPTURA", value: "150V", color: "red" },
    sfx: [
      { file: "electrical_hum.wav", offsetSec: 0.0, volume: 0.30 },
      { file: "sub_boom.wav", offsetSec: 0.25, volume: 0.48 },
    ],
    pauseAfter: 0.11,
  },
  {
    id: "07_giro_cenital_cable",
    act: 2,
    text: "Pero lo aterrador no era la máquina: las descargas eran falsas.",
    hudTag: "GIRO PSICOLÓGICO",
    hudMetric: { label: "DESCARGA REAL", value: "0 VOLTIOS", color: "cyan" },
    sfx: [
      { file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.45 },
      { file: "ding_clinical.wav", offsetSec: 0.55, volume: 0.38 },
    ],
    pauseAfter: 0.10,
  },
  {
    id: "08_autoridad_bata",
    act: 2,
    text: "Solo había un desconocido con bata blanca y portapapeles.",
    hudTag: "VARIABLE OCULTA",
    hudMetric: { label: "SÍMBOLO", value: "BATA BLANCA", color: "cyan" },
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.05, volume: 0.52 }],
    pauseAfter: 0.09,
  },
  {
    id: "09_ots_orden_calma",
    act: 2,
    text: "Sin amenazas repetía: el experimento requiere que continúe.",
    hudTag: "PROTOCOLO DE OBEDIENCIA",
    hudMetric: { label: "COERCIÓN FÍSICA", value: "NINGUNA", color: "amber" },
    sfx: [{ file: "heartbeat.wav", offsetSec: 0.15, volume: 0.52 }],
    pauseAfter: 0.09,
  },
  {
    id: "10_mano_temblando_450v",
    act: 2,
    text: "Sudaban, temblaban y protestaban, pero siguieron presionando.",
    hudTag: "CONFLICTO INTERNO",
    hudMetric: { label: "NIVEL CRÍTICO", value: "450V · XXX", color: "red" },
    sfx: [
      { file: "switch_click.wav", offsetSec: 1.45, volume: 0.58 },
      { file: "electrical_hum.wav", offsetSec: 1.50, volume: 0.32 },
    ],
    pauseAfter: 0.10,
  },
  {
    id: "11_estado_agentico_3d",
    act: 2,
    text: "Milgram lo llamó estado agéntico: ceder tu conciencia a la autoridad.",
    hudTag: "MECANISMO CEREBRAL",
    hudMetric: { label: "MODO ACTIVO", value: "ESTADO AGÉNTICO", color: "cyan" },
    sfx: [
      { file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.44 },
      { file: "ding_clinical.wav", offsetSec: 0.3, volume: 0.38 },
    ],
    pauseAfter: 0.09,
  },
  {
    id: "12_multitud_65pct",
    act: 3,
    text: "El sesenta y cinco por ciento apretó la descarga máxima.",
    hudTag: "VEREDICTO FINAL",
    hudMetric: { label: "OBEDIENCIA TOTAL", value: "65% · 26/40", color: "red" },
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.05, volume: 0.58 }],
    pauseAfter: 0.10,
  },
  {
    id: "13_espejo_moderno",
    act: 3,
    text: "Hoy no hay voltios, pero esa bata blanca sigue ahí.",
    hudTag: "EFECTO COTIDIANO",
    hudMetric: { label: "AUTORIDAD HOY", value: "ACTIVA", color: "amber" },
    sfx: [{ file: "heartbeat.wav", offsetSec: 0.1, volume: 0.48 }],
    pauseAfter: 0.09,
  },
  {
    id: "14_cierre_cta_l01",
    act: 3,
    text: "¿En qué voltio pararías tú? El expediente completo está abajo.",
    hudTag: "EXPEDIENTE #01 COMPLETO",
    hudMetric: { label: "VER DOCUMENTAL", value: "VIDEO ABAJO ↓", color: "amber" },
    sfx: [
      { file: "sub_boom.wav", offsetSec: 0.05, volume: 0.50 },
      { file: "ding_clinical.wav", offsetSec: 1.35, volume: 0.40 },
    ],
    pauseAfter: 0.35,
  },
];

// Palabras clave para resaltar color en subtitulos
const RED_WORDS = new Set([
  "final", "sesenta", "cinco", "cuatrocientos", "cincuenta", "voltios",
  "descarga", "descargas", "máxima", "gritaba", "parar", "aterrador",
  "falsas", "presionando", "basta", "pararías", "voltio",
]);
const AMBER_WORDS = new Set([
  "cuarenta", "psiquiatras", "uno", "ciento", "cuatro", "puntos",
  "treinta", "palancas", "quince", "bata", "blanca", "portapapeles",
  "amenazas", "sudaban", "temblaban", "protestaban", "autoridad",
  "expediente", "abajo", "hoy",
]);
const CYAN_WORDS = new Set([
  "yale", "milgram", "experimento", "alumno", "máquina", "requiere",
  "continúe", "estado", "agéntico", "conciencia", "completo", "eléctrica",
]);

function getHighlight(wordText) {
  const clean = wordText.toLowerCase().replace(/[.,;:!?¿¡"()…]/g, "");
  if (RED_WORDS.has(clean)) return "red";
  if (AMBER_WORDS.has(clean)) return "amber";
  if (CYAN_WORDS.has(clean)) return "cyan";
  return undefined;
}

function getAudioDurationSec(filePath) {
  const out = execFileSync(
    "ffprobe",
    ["-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", filePath],
    { encoding: "utf8" }
  ).trim();
  return parseFloat(out);
}

console.log("=== 1/3 Generando locuciones WordBoundary (es-ES-AlvaroNeural) ===");
const trimmedPaths = [];
const shots = [];
const allWords = [];
let cursorSec = 0;

for (const beat of BEATS) {
  const rawMp3 = path.join(BEATS_DIR, `${beat.id}_raw.mp3`);
  const metaJson = path.join(BEATS_DIR, `${beat.id}_raw.json`);
  let res;
  if (fs.existsSync(rawMp3) && fs.existsSync(metaJson)) {
    const cached = JSON.parse(fs.readFileSync(metaJson, "utf8"));
    if (cached.text === beat.text && cached.voice === VOICE && cached.rate === RATE && cached.pitch === PITCH) {
      res = { words: cached.words };
    }
  }
  if (!res) {
    res = synthesizeToDisk({
      text: beat.text,
      voice: VOICE,
      rate: RATE,
      pitch: PITCH,
      outMp3Path: rawMp3,
    });
    fs.writeFileSync(metaJson, JSON.stringify({ text: beat.text, voice: VOICE, rate: RATE, pitch: PITCH, words: res.words }, null, 2), "utf8");
  }

  const rawDur = getAudioDurationSec(rawMp3);
  const firstW = res.words[0];
  const lastW = res.words[res.words.length - 1];
  const trimStart = Math.max(0, firstW.start - 0.03);
  const trimEnd = Math.min(rawDur, lastW.start + lastW.dur + 0.07);
  const speechDur = trimEnd - trimStart;
  const clipDur = speechDur + beat.pauseAfter;

  const trimmedWav = path.join(BEATS_DIR, `${beat.id}_trim.wav`);
  // Recortar silencios muertos via stdout pipe:1 para que Node escriba directo al disco real
  const trimBuf = execFileSync("ffmpeg", [
    "-loglevel", "error",
    "-i", rawMp3,
    "-af", `atrim=start=${trimStart.toFixed(4)}:end=${trimEnd.toFixed(4)},asetpts=PTS-STARTPTS,apad=pad_dur=${beat.pauseAfter.toFixed(4)}`,
    "-ar", "44100",
    "-ac", "2",
    "-c:a", "pcm_s16le",
    "-f", "wav",
    "pipe:1",
  ], { maxBuffer: 50 * 1024 * 1024 });
  fs.writeFileSync(trimmedWav, trimBuf);

  const actualDur = getAudioDurationSec(trimmedWav);
  const startSec = cursorSec;
  const endSec = startSec + actualDur;

  const beatWords = res.words.map((w) => {
    const start = Number((startSec + (w.start - trimStart)).toFixed(3));
    const dur = Number(w.dur.toFixed(3));
    const hl = getHighlight(w.text);
    const obj = { text: w.text, start, dur };
    if (hl) obj.highlight = hl;
    return obj;
  });
  allWords.push(...beatWords);

  shots.push({
    id: beat.id,
    act: beat.act,
    text: beat.text,
    startSec: Number(startSec.toFixed(3)),
    endSec: Number(endSec.toFixed(3)),
    durSec: Number(actualDur.toFixed(3)),
    blenderFrames24: Math.max(24, Math.ceil(actualDur * 24) + 2), // +2 frames colchon de seguridad
    remotionStartFrame: Math.round(startSec * 30),
    remotionDurFrames: Math.round(endSec * 30) - Math.round(startSec * 30),
    videoStaticPath: `renders/s001/${beat.id}.mp4`,
    hudTag: beat.hudTag,
    hudMetric: beat.hudMetric,
    sfx: beat.sfx.map((s) => ({
      file: `audio/s001/sfx/${s.file}`,
      triggerSec: Number((startSec + s.offsetSec).toFixed(3)),
      triggerFrame30: Math.round((startSec + s.offsetSec) * 30),
      volume: s.volume,
    })),
  });

  trimmedPaths.push(trimmedWav);
  cursorSec = endSec;
  console.log(`  OK ${beat.id} -> ${actualDur.toFixed(2)}s (${beatWords.length} palabras) [${startSec.toFixed(2)}s..${endSec.toFixed(2)}s]`);
}

console.log("\n=== 2/3 Ensamblando pista maestra de locucion (normalizada + compresion suave) ===");
const concatListPath = path.join(BEATS_DIR, "concat_list.txt");
fs.writeFileSync(
  concatListPath,
  trimmedPaths.map((p) => `file '${p.replace(/\\/g, "/")}'`).join("\n"),
  "utf8"
);

const masterNarrationWav = path.join(AUDIO_DIR, "narration_master.wav");
const masterBuf = execFileSync("ffmpeg", [
  "-loglevel", "error",
  "-f", "concat",
  "-safe", "0",
  "-i", concatListPath,
  "-af", "highpass=f=75,acompressor=threshold=-16dB:ratio=2.5:attack=8:release=120,loudnorm=I=-15:TP=-1.5:LRA=7",
  "-ar", "44100",
  "-ac", "2",
  "-c:a", "pcm_s16le",
  "-f", "wav",
  "pipe:1",
], { maxBuffer: 120 * 1024 * 1024 });
fs.writeFileSync(masterNarrationWav, masterBuf);

const totalDurSec = getAudioDurationSec(masterNarrationWav);
const totalFrames30 = Math.ceil(totalDurSec * 30);
// Asegurar que el ultimo plano cubra exactamente hasta totalFrames30
const lastShot = shots[shots.length - 1];
lastShot.remotionDurFrames = totalFrames30 - lastShot.remotionStartFrame;

console.log(`  OK narration_master.wav -> ${totalDurSec.toFixed(2)}s (${totalFrames30} frames @ 30fps)`);

console.log("\n=== 3/3 Sintetizando BGM Dark Ambient 0% copyright + SFX en Node.js ===");
generateDarkAmbientBgm(path.join(AUDIO_DIR, "bgm_dark_ambient.wav"), totalDurSec + 0.5);
generateSubBoom(path.join(SFX_DIR, "sub_boom.wav"));
generateSwitchClick(path.join(SFX_DIR, "switch_click.wav"), 1, 0.14);
generateSwitchClick(path.join(SFX_DIR, "switch_cascade.wav"), 5, 0.18);
generateHeartbeat(path.join(SFX_DIR, "heartbeat.wav"));
generateWhooshDark(path.join(SFX_DIR, "whoosh_dark.wav"));
generateElectricalHum(path.join(SFX_DIR, "electrical_hum.wav"), 1.35);
generateDingClinical(path.join(SFX_DIR, "ding_clinical.wav"));
console.log("  OK BGM + 7 archivos SFX generados (100% originales, 0% copyright)");

const manifest = {
  code: "S-001",
  title: "40 psiquiatras apostaron menos del 1%… pero el 65% apretó la descarga máxima",
  voice: { name: VOICE, rate: RATE, pitch: PITCH },
  fps: 30,
  blenderFps: 24,
  totalDurSec: Number(totalDurSec.toFixed(3)),
  totalFrames30,
  audio: {
    narration: "audio/s001/narration_master.wav",
    bgm: "audio/s001/bgm_dark_ambient.wav",
    bgmVolume: 0.12, // 12% segun regla oficial (10-13%)
  },
  shots,
  words: allWords,
};

fs.writeFileSync(MANIFEST_PATH, JSON.stringify(manifest, null, 2), "utf8");
console.log(`\nOK Manifiesto guardado: ${MANIFEST_PATH}`);
console.log(`   Total planos: ${shots.length} | Duracion total: ${totalDurSec.toFixed(2)}s | Palabras: ${allWords.length}`);
