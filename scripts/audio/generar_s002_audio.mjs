/**
 * generar_s002_audio.mjs — Produce el paquete completo de audio + manifiesto sincronizado
 * en BUCLE INFINITO (Seamless Loop) para el Short 3D S-002:
 * "Las 4 frases exactas con las que un desconocido te hace obedecer sin amenazas"
 *
 * REGLAS CRITICAS:
 * 1. Todo se escribe al disco real desde Node.js (ffmpeg siempre via pipe:1 -> fs.writeFileSync).
 * 2. Bucle narrativo exacto: Beat 14 se sintetiza con continuacion natural ("...nunca te dominarian las cuatro frases")
 *    y se recorta exactamente tras "dominarian" via WordBoundary para enlazar sin caida tonal con Beat 01!
 * 3. BGM Dark Ambient generado en bucle circular (seamlessLoop: true).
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
const AUDIO_DIR = path.join(ROOT, "public", "audio", "s002");
const BEATS_DIR = path.join(AUDIO_DIR, "beats");
const SFX_DIR = path.join(AUDIO_DIR, "sfx");
const MANIFEST_PATH = path.join(ROOT, "src", "shorts", "s002", "s002_manifest.json");

for (const d of [AUDIO_DIR, BEATS_DIR, SFX_DIR, path.dirname(MANIFEST_PATH)]) {
  fs.mkdirSync(d, { recursive: true });
}

const VOICE = "es-ES-AlvaroNeural";
const RATE = "+6%";
const PITCH = "-2Hz";

// 14 planos distintos (2.5s - 3.9s) con BUCLE INFINITO 14 -> 01
const BEATS = [
  {
    id: "01_hook_loop_open",
    act: 1,
    text: "Las cuatro frases exactas con las que un desconocido te hace obedecer sin amenazas.",
    hudTag: "EXPEDIENTE #01 · PROTOCOLO VERBAL",
    hudMetric: { label: "COERCIÓN FÍSICA", value: "0%", color: "cyan" },
    sfx: [
      { file: "sub_boom.wav", offsetSec: 0.0, volume: 0.45 },
      { file: "ding_clinical.wav", offsetSec: 0.2, volume: 0.32 },
    ],
    pauseAfter: 0.08,
  },
  {
    id: "02_yale_guion_oculto",
    act: 1,
    text: "En Yale, Milgram prohibió gritar o usar fuerza física.",
    hudTag: "YALE · 1961",
    hudMetric: { label: "AMENAZAS", value: "PROHIBIDAS", color: "amber" },
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.38 }],
    pauseAfter: 0.08,
  },
  {
    id: "03_cuatro_escalones_3d",
    act: 1,
    text: "El experimentador solo podía leer cuatro órdenes en escalera.",
    hudTag: "ESCALADA VERBAL",
    hudMetric: { label: "PROTOCOLO", value: "4 NIVELES", color: "cyan" },
    sfx: [{ file: "switch_cascade.wav", offsetSec: 0.15, volume: 0.45 }],
    pauseAfter: 0.09,
  },
  {
    id: "04_frase1_cortesia",
    act: 1,
    text: "Frase uno: por favor continúe, cortesía que desarma sospechas.",
    hudTag: "FRASE 01 · CORTESÍA",
    hudMetric: { label: "NIVEL 1", value: "«POR FAVOR»", color: "cyan" },
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.05, volume: 0.36 }],
    pauseAfter: 0.08,
  },
  {
    id: "05_sujeto_acepta_paso1",
    act: 1,
    text: "Suena tan amable que tu cerebro ni detecta obediencia.",
    hudTag: "RESISTENCIA INICIAL",
    hudMetric: { label: "ALERTA MENTAL", value: "APAGADA", color: "cyan" },
    sfx: [{ file: "switch_click.wav", offsetSec: 0.45, volume: 0.40 }],
    pauseAfter: 0.09,
  },
  {
    id: "06_frase2_institucion",
    act: 2,
    text: "Frase dos: el experimento requiere que continúe, ahí cambia todo.",
    hudTag: "FRASE 02 · DEBER",
    hudMetric: { label: "NIVEL 2", value: "«REQUIERE»", color: "amber" },
    sfx: [
      { file: "sub_boom.wav", offsetSec: 0.05, volume: 0.50 },
      { file: "heartbeat.wav", offsetSec: 0.45, volume: 0.45 },
    ],
    pauseAfter: 0.09,
  },
  {
    id: "07_transferencia_culpa_3d",
    act: 2,
    text: "Ya no te lo pide él, te lo exige la institución.",
    hudTag: "MECANISMO OCULTO",
    hudMetric: { label: "CONTROL", value: "INSTITUCIONAL", color: "amber" },
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.42 }],
    pauseAfter: 0.08,
  },
  {
    id: "08_frase3_esencial",
    act: 2,
    text: "Frase tres: es absolutamente esencial que continúe, urgencia pura.",
    hudTag: "FRASE 03 · URGENCIA",
    hudMetric: { label: "NIVEL 3", value: "«ESENCIAL»", color: "amber" },
    sfx: [
      { file: "sub_boom.wav", offsetSec: 0.05, volume: 0.52 },
      { file: "ding_clinical.wav", offsetSec: 0.35, volume: 0.34 },
    ],
    pauseAfter: 0.08,
  },
  {
    id: "09_sujeto_tension_consola",
    act: 2,
    text: "El voluntario duda, suda y protesta, pero nadie levanta la voz.",
    hudTag: "CONFLICTO MORAL",
    hudMetric: { label: "VOLTAJE", value: "300V · ALERTA", color: "red" },
    sfx: [
      { file: "heartbeat.wav", offsetSec: 0.1, volume: 0.52 },
      { file: "electrical_hum.wav", offsetSec: 0.35, volume: 0.25 },
    ],
    pauseAfter: 0.08,
  },
  {
    id: "10_frase4_sin_eleccion",
    act: 2,
    text: "Y frase cuatro: no tiene otra elección, debe continuar.",
    hudTag: "FRASE 04 · MANDATO",
    hudMetric: { label: "NIVEL 4", value: "«DEBE CONTINUAR»", color: "red" },
    sfx: [
      { file: "sub_boom.wav", offsetSec: 0.05, volume: 0.58 },
      { file: "switch_click.wav", offsetSec: 1.5, volume: 0.52 },
    ],
    pauseAfter: 0.09,
  },
  {
    id: "11_puerta_abierta_ilusion",
    act: 3,
    text: "Lo brutal es que la puerta siempre estuvo abierta para irse.",
    hudTag: "PARADOJA REAL",
    hudMetric: { label: "SALIDA", value: "PUERTA ABIERTA", color: "cyan" },
    sfx: [
      { file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.44 },
      { file: "ding_clinical.wav", offsetSec: 0.4, volume: 0.38 },
    ],
    pauseAfter: 0.09,
  },
  {
    id: "12_multitud_palabras_3d",
    act: 3,
    text: "Solo cuatro frases llevaron al sesenta y cinco por ciento al final.",
    hudTag: "VEREDICTO YALE",
    hudMetric: { label: "OBEDIENCIA TOTAL", value: "65% · 450V", color: "red" },
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.05, volume: 0.56 }],
    pauseAfter: 0.08,
  },
  {
    id: "13_oficina_hoy_frases",
    act: 3,
    text: "Hoy las escuchas igual: son políticas de la empresa.",
    hudTag: "EFECTO COTIDIANO",
    hudMetric: { label: "VERSIÓN ACTUAL", value: "«SON POLÍTICAS»", color: "amber" },
    sfx: [{ file: "heartbeat.wav", offsetSec: 0.1, volume: 0.46 }],
    pauseAfter: 0.08,
  },
  {
    id: "14_cierre_loop_close",
    act: 3,
    // Sintetizamos con continuacion real y recortamos justo tras "dominarian" (13 palabras utiles) para bucle perfecto!
    text: "El expediente completo está abajo, por si crees que a ti nunca te dominarían",
    ttsOverrideText: "El expediente completo está abajo, por si crees que a ti nunca te dominarían las cuatro frases exactas.",
    keepWordCount: 14,
    hudTag: "EXPEDIENTE #01 COMPLETO",
    hudMetric: { label: "VER DOCUMENTAL", value: "VIDEO ABAJO ↓", color: "amber" },
    sfx: [
      { file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.38 },
      { file: "ding_clinical.wav", offsetSec: 0.3, volume: 0.36 },
    ],
    pauseAfter: 0.02, // Cero silencio al final -> enlace instantaneo al segundo 0.0!
  },
];

const RED_WORDS = new Set([
  "amenazas", "prohibió", "gritar", "insultar", "urgencia", "salida",
  "suda", "protesta", "cuatro", "elección", "debe", "brutal",
  "sesenta", "cinco", "final", "dominarían",
]);
const AMBER_WORDS = new Set([
  "frases", "exactas", "obedecer", "órdenes", "escalera", "requiere",
  "institución", "absolutamente", "esencial", "políticas", "empresa",
  "expediente", "abajo", "hoy",
]);
const CYAN_WORDS = new Set([
  "yale", "milgram", "experimento", "continúe", "continuar", "cortesía",
  "cerebro", "obediencia", "puerta", "abierta", "completo", "desconocido",
]);

function getHighlight(wordText) {
  const clean = wordText.toLowerCase().replace(/[.,;:!?¿¡"()…«»]/g, "");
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

console.log("=== 1/3 Generando locuciones WordBoundary en BUCLE (es-ES-AlvaroNeural) ===");
const trimmedPaths = [];
const shots = [];
const allWords = [];
let cursorSec = 0;

for (let idx = 0; idx < BEATS.length; idx++) {
  const beat = BEATS[idx];
  const ttsText = beat.ttsOverrideText || beat.text;
  const rawMp3 = path.join(BEATS_DIR, `${beat.id}_raw.mp3`);
  const metaJson = path.join(BEATS_DIR, `${beat.id}_raw.json`);

  let res;
  if (fs.existsSync(rawMp3) && fs.existsSync(metaJson)) {
    const cached = JSON.parse(fs.readFileSync(metaJson, "utf8"));
    if (cached.ttsText === ttsText && cached.voice === VOICE && cached.rate === RATE && cached.pitch === PITCH) {
      res = { words: cached.words };
    }
  }
  if (!res) {
    res = synthesizeToDisk({
      text: ttsText,
      voice: VOICE,
      rate: RATE,
      pitch: PITCH,
      outMp3Path: rawMp3,
    });
    fs.writeFileSync(
      metaJson,
      JSON.stringify({ ttsText, voice: VOICE, rate: RATE, pitch: PITCH, words: res.words }, null, 2),
      "utf8"
    );
  }

  const rawDur = getAudioDurationSec(rawMp3);
  const keptWords = beat.keepWordCount ? res.words.slice(0, beat.keepWordCount) : res.words;
  const firstW = keptWords[0];
  const lastW = keptWords[keptWords.length - 1];

  // Para el plano 01 (inicio del bucle), cero padding inicial para ataque instantaneo desde el cierre!
  const leadPad = idx === 0 ? 0.01 : 0.025;
  const tailPad = beat.keepWordCount ? 0.015 : 0.065;
  const trimStart = Math.max(0, firstW.start - leadPad);
  const trimEnd = Math.min(rawDur, lastW.start + lastW.dur + tailPad);

  const trimmedWav = path.join(BEATS_DIR, `${beat.id}_trim.wav`);
  const afParts = [
    `atrim=start=${trimStart.toFixed(4)}:end=${trimEnd.toFixed(4)}`,
    "asetpts=PTS-STARTPTS",
  ];
  if (beat.pauseAfter > 0.005) {
    afParts.push(`apad=pad_dur=${beat.pauseAfter.toFixed(4)}`);
  }
  // Micro-fade de 8ms en el recorte del bucle para cero clicks digitales
  if (beat.keepWordCount) {
    const durEst = trimEnd - trimStart;
    afParts.push(`afade=t=out:st=${Math.max(0, durEst - 0.012).toFixed(4)}:d=0.012`);
  }

  const trimBuf = execFileSync(
    "ffmpeg",
    ["-loglevel", "error", "-i", rawMp3, "-af", afParts.join(","), "-ar", "44100", "-ac", "2", "-c:a", "pcm_s16le", "-f", "wav", "pipe:1"],
    { maxBuffer: 50 * 1024 * 1024 }
  );
  fs.writeFileSync(trimmedWav, trimBuf);

  const actualDur = getAudioDurationSec(trimmedWav);
  const startSec = cursorSec;
  const endSec = startSec + actualDur;

  const beatWords = keptWords.map((w) => {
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
    blenderFrames24: Math.max(24, Math.ceil(actualDur * 24) + 2),
    remotionStartFrame: Math.round(startSec * 30),
    remotionDurFrames: Math.round(endSec * 30) - Math.round(startSec * 30),
    videoStaticPath: `renders/s002/${beat.id}.mp4`,
    hudTag: beat.hudTag,
    hudMetric: beat.hudMetric,
    sfx: beat.sfx.map((s) => ({
      file: `audio/s002/sfx/${s.file}`,
      triggerSec: Number((startSec + s.offsetSec).toFixed(3)),
      triggerFrame30: Math.round((startSec + s.offsetSec) * 30),
      volume: s.volume,
    })),
  });

  trimmedPaths.push(trimmedWav);
  cursorSec = endSec;
  console.log(`  OK ${beat.id} -> ${actualDur.toFixed(2)}s (${beatWords.length} palabras, ultima="${beatWords[beatWords.length - 1].text}") [${startSec.toFixed(2)}s..${endSec.toFixed(2)}s]`);
}

console.log("\n=== 2/3 Ensamblando pista maestra de locucion (disco real via pipe:1) ===");
const concatListPath = path.join(BEATS_DIR, "concat_list.txt");
fs.writeFileSync(
  concatListPath,
  trimmedPaths.map((p) => `file '${p.replace(/\\/g, "/")}'`).join("\n"),
  "utf8"
);

const masterNarrationWav = path.join(AUDIO_DIR, "narration_master.wav");
const masterBuf = execFileSync(
  "ffmpeg",
  [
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
  ],
  { maxBuffer: 120 * 1024 * 1024 }
);
fs.writeFileSync(masterNarrationWav, masterBuf);

const totalDurSec = getAudioDurationSec(masterNarrationWav);
const totalFrames30 = Math.round(totalDurSec * 30);
const lastShot = shots[shots.length - 1];
lastShot.remotionDurFrames = totalFrames30 - lastShot.remotionStartFrame;

console.log(`  OK narration_master.wav -> ${totalDurSec.toFixed(2)}s (${totalFrames30} frames @ 30fps)`);

console.log("\n=== 3/3 Sintetizando BGM Dark Ambient en BUCLE CIRCULAR (0% copyright) + SFX ===");
generateDarkAmbientBgm(path.join(AUDIO_DIR, "bgm_dark_ambient.wav"), totalDurSec, { seamlessLoop: true });
generateSubBoom(path.join(SFX_DIR, "sub_boom.wav"));
generateSwitchClick(path.join(SFX_DIR, "switch_click.wav"), 1, 0.14);
generateSwitchClick(path.join(SFX_DIR, "switch_cascade.wav"), 4, 0.22);
generateHeartbeat(path.join(SFX_DIR, "heartbeat.wav"));
generateWhooshDark(path.join(SFX_DIR, "whoosh_dark.wav"));
generateElectricalHum(path.join(SFX_DIR, "electrical_hum.wav"), 1.3);
generateDingClinical(path.join(SFX_DIR, "ding_clinical.wav"));
console.log("  OK BGM circular (seamlessLoop=true) + 7 SFX generados en disco real");

const manifest = {
  code: "S-002",
  title: "Las 4 frases exactas con las que un desconocido te hace obedecer sin amenazas",
  seamlessLoop: true,
  loopSeam: "...por si crees que a ti nunca te dominarían -> Las cuatro frases exactas...",
  voice: { name: VOICE, rate: RATE, pitch: PITCH },
  fps: 30,
  blenderFps: 24,
  totalDurSec: Number(totalDurSec.toFixed(3)),
  totalFrames30,
  audio: {
    narration: "audio/s002/narration_master.wav",
    bgm: "audio/s002/bgm_dark_ambient.wav",
    bgmVolume: 0.12,
  },
  shots,
  words: allWords,
};

fs.writeFileSync(MANIFEST_PATH, JSON.stringify(manifest, null, 2), "utf8");
console.log(`\nOK Manifiesto guardado: ${MANIFEST_PATH}`);
console.log(`   Total planos: ${shots.length} | Duracion total: ${totalDurSec.toFixed(2)}s | Palabras: ${allWords.length}`);
