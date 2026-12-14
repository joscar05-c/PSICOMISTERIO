/**
 * generar_s008_audio.mjs — Produce el paquete completo de audio + manifiesto sincronizado
 * en BUCLE INFINITO (Seamless Loop) para el Short 3D S-008 (Satelite #3 de L-02):
 * "Por qué UN solo aliado rompe casi por completo la presión social (Asch 1951)"
 *
 * REGLAS CRITICAS:
 * 1. Todo se escribe al disco real desde Node.js (ffmpeg siempre via pipe:1 -> fs.writeFileSync).
 * 2. Bucle narrativo exacto: Beat 14 se sintetiza con continuacion real ("...para que entiendas hoy cómo un solo aliado...")
 *    y se recorta justo tras "cómo" via WordBoundary para enlazar en un solo respiro con Beat 01!
 * 3. BGM Dark Ambient en bucle circular (seamlessLoop: true, 12%, 0% copyright).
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
const AUDIO_DIR = path.join(ROOT, "public", "audio", "s008");
const BEATS_DIR = path.join(AUDIO_DIR, "beats");
const SFX_DIR = path.join(AUDIO_DIR, "sfx");
const MANIFEST_PATH = path.join(ROOT, "src", "shorts", "s008", "s008_manifest.json");

for (const d of [AUDIO_DIR, BEATS_DIR, SFX_DIR, path.dirname(MANIFEST_PATH)]) {
  fs.mkdirSync(d, { recursive: true });
}

const VOICE = "es-ES-AlvaroNeural";
const RATE = "+6%";
const PITCH = "-2Hz";

const BEATS = [
  {
    id: "01_hook_un_aliado_open",
    act: 1,
    text: "Un solo aliado rompe casi por completo la presión social.",
    hudTag: "EXPEDIENTE #02 · ASCH 1951",
    hudMetric: { label: "EFECTO ALIADO", value: "-80% PRESIÓN", color: "cyan" },
    sfx: [
      { file: "sub_boom.wav", offsetSec: 0.0, volume: 0.48 },
      { file: "ding_clinical.wav", offsetSec: 0.22, volume: 0.36 },
    ],
    pauseAfter: 0.08,
  },
  {
    id: "02_muro_siete_actores",
    act: 1,
    text: "En el experimento de Asch, siete actores mentían juntos sobre una línea.",
    hudTag: "UNANIMIDAD PERFECTA",
    hudMetric: { label: "CÓMPLICES", value: "7 AL UNÍSONO", color: "red" },
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.38 }],
    pauseAfter: 0.08,
  },
  {
    id: "03_tasa_37_pct",
    act: 1,
    text: "Frente a ese muro perfecto, el treinta y siete por ciento cedió.",
    hudTag: "SIN ALIADOS",
    hudMetric: { label: "RESPUESTAS FALSAS", value: "37%", color: "red" },
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.14, volume: 0.54 }],
    pauseAfter: 0.08,
  },
  {
    id: "04_un_solo_verdad",
    act: 1,
    text: "Pero Asch hizo un cambio mínimo: le pidió a uno decir la verdad.",
    hudTag: "VARIACIÓN CLAVE",
    hudMetric: { label: "CAMBIO", value: "1 SOLO ALIADO", color: "cyan" },
    sfx: [{ file: "switch_click.wav", offsetSec: 0.22, volume: 0.48 }],
    pauseAfter: 0.08,
  },
  {
    id: "05_desplome_5_5_pct",
    act: 1,
    text: "El hechizo se rompió al instante: la conformidad cayó hasta el cinco por ciento.",
    hudTag: "COLAPSO INMEDIATO",
    hudMetric: { label: "DESPLOME", value: "37% → 5.5%", color: "cyan" },
    sfx: [
      { file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.44 },
      { file: "ding_clinical.wav", offsetSec: 0.38, volume: 0.46 },
    ],
    pauseAfter: 0.09,
  },
  {
    id: "06_giro_mas_loco",
    act: 2,
    text: "Espera: lo más genial llegó en la siguiente prueba del laboratorio.",
    hudTag: "GIRO INESPERADO",
    hudMetric: { label: "SEGUNDA PRUEBA", value: "DISIDENTE", color: "amber" },
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.40 }],
    pauseAfter: 0.08,
  },
  {
    id: "07_aliado_equivocado",
    act: 2,
    text: "Asch le ordenó al disidente dar otra respuesta... también equivocada.",
    hudTag: "TERCERA RESPUESTA",
    hudMetric: { label: "ALIADO", value: "SIN RAZÓN", color: "amber" },
    sfx: [{ file: "switch_click.wav", offsetSec: 0.20, volume: 0.46 }],
    pauseAfter: 0.08,
  },
  {
    id: "08_caida_9_pct",
    act: 2,
    text: "Aun equivocado, la conformidad volvió a hundirse hasta el nueve por ciento.",
    hudTag: "RESULTADO SORPRESA",
    hudMetric: { label: "CONFORMIDAD", value: "37% → 9%", color: "cyan" },
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.14, volume: 0.52 }],
    pauseAfter: 0.08,
  },
  {
    id: "09_clave_unanimidad",
    act: 2,
    text: "¿Por qué? Porque lo que paraliza tu mente no es la mayoría, es la unanimidad.",
    hudTag: "EL SECRETO REAL",
    hudMetric: { label: "CLAVE", value: "UNANIMIDAD", color: "amber" },
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.14, volume: 0.42 }],
    pauseAfter: 0.08,
  },
  {
    id: "10_aliado_sale_sala",
    act: 2,
    text: "De hecho, cuando ese aliado salía de la sala, la presión regresaba entera.",
    hudTag: "RETORNO DEL MURO",
    hudMetric: { label: "SIN GRIETA", value: "VUELVE A 37%", color: "red" },
    sfx: [{ file: "heartbeat.wav", offsetSec: 0.15, volume: 0.52 }],
    pauseAfter: 0.08,
  },
  {
    id: "11_silencio_en_trabajo",
    act: 3,
    text: "En tu trabajo o tu grupo, muchos dudan igual que tú en silencio.",
    hudTag: "EN TU VIDA HOY",
    hudMetric: { label: "TU SALA", value: "SILENCIO GRUPAL", color: "amber" },
    sfx: [{ file: "heartbeat.wav", offsetSec: 0.12, volume: 0.46 }],
    pauseAfter: 0.08,
  },
  {
    id: "12_frase_que_libera",
    act: 3,
    text: "Basta alguien diciendo con calma: «Yo veo otra cosa» para liberar al resto.",
    hudTag: "EL EFECTO 5.5%",
    hudMetric: { label: "UNA SOLA VOZ", value: "LIBERA A TODOS", color: "cyan" },
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.18, volume: 0.44 }],
    pauseAfter: 0.08,
  },
  {
    id: "13_primera_grieta",
    act: 3,
    text: "No esperes al aliado perfecto: sé hoy la primera grieta del muro.",
    hudTag: "ANTÍDOTO SOCIAL",
    hudMetric: { label: "TU ROL", value: "PRIMERA GRIETA", color: "amber" },
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.12, volume: 0.48 }],
    pauseAfter: 0.08,
  },
  {
    id: "14_cierre_loop_close",
    act: 3,
    text: "El expediente completo está abajo, para que entiendas hoy cómo",
    ttsOverrideText:
      "El expediente completo está abajo, para que entiendas hoy cómo un solo aliado rompe casi por completo la presión social.",
    keepWordCount: 10,
    hudTag: "EXPEDIENTE #02 COMPLETO",
    hudMetric: { label: "VER DOCUMENTAL", value: "VIDEO ABAJO ↓", color: "amber" },
    sfx: [
      { file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.36 },
      { file: "ding_clinical.wav", offsetSec: 0.32, volume: 0.34 },
    ],
    pauseAfter: 0.02,
  },
];

const RED_WORDS = new Set([
  "presión", "mentían", "muro", "cedió", "treinta", "paraliza",
  "regresaba", "equivocada", "equivocado", "silencio",
]);
const AMBER_WORDS = new Set([
  "unanimidad", "mayoría", "grieta", "primera", "genial", "disidente",
  "calma", "expediente", "abajo", "cómo", "hoy", "siete",
]);
const CYAN_WORDS = new Set([
  "aliado", "rompe", "verdad", "cinco", "nueve", "liberar",
  "completo", "asch", "instante", "hundirse", "entiendas",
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

console.log("=== 1/3 Generando locuciones WordBoundary en BUCLE S-008 (es-ES-AlvaroNeural) ===");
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
    videoStaticPath: `renders/s008/${beat.id}.mp4`,
    hudTag: beat.hudTag,
    hudMetric: beat.hudMetric,
    sfx: beat.sfx.map((s) => ({
      file: `audio/s008/sfx/${s.file}`,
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
generateHeartbeat(path.join(SFX_DIR, "heartbeat.wav"));
generateWhooshDark(path.join(SFX_DIR, "whoosh_dark.wav"));
generateElectricalHum(path.join(SFX_DIR, "electrical_hum.wav"), 1.3);
generateDingClinical(path.join(SFX_DIR, "ding_clinical.wav"));
console.log("  OK BGM circular (seamlessLoop=true) + 6 SFX generados en disco real");

const manifest = {
  code: "S-008",
  title: "Por qué UN solo aliado rompe casi por completo la presión social (Asch 1951)",
  seamlessLoop: true,
  loopSeam: "...para que entiendas hoy cómo -> Un solo aliado rompe casi por completo la presión social.",
  voice: { name: VOICE, rate: RATE, pitch: PITCH },
  fps: 30,
  blenderFps: 24,
  totalDurSec: Number(totalDurSec.toFixed(3)),
  totalFrames30,
  audio: {
    narration: "audio/s008/narration_master.wav",
    bgm: "audio/s008/bgm_dark_ambient.wav",
    bgmVolume: 0.12,
  },
  shots,
  words: allWords,
};

fs.writeFileSync(MANIFEST_PATH, JSON.stringify(manifest, null, 2), "utf8");
console.log(`\nOK Manifiesto guardado: ${MANIFEST_PATH}`);
console.log(`   Total planos: ${shots.length} | Duracion total: ${totalDurSec.toFixed(2)}s | Palabras: ${allWords.length}`);
