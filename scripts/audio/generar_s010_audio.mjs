/**
 * generar_s010_audio.mjs — Produce el paquete completo de audio + manifiesto sincronizado
 * en BUCLE INFINITO (Seamless Loop) para el Short 3D S-010 (Satelite #5 y cierre del Bloque 2 L-02):
 * "El truco de 3 segundos para no caer en la presión de grupo en reuniones reales"
 *
 * REGLAS CRITICAS:
 * 1. Todo se escribe al disco real desde Node.js (ffmpeg siempre via pipe:1 -> fs.writeFileSync).
 * 2. Bucle narrativo exacto: Beat 14 se sintetiza con continuacion real
 *    ("...para que recuerdes siempre cómo con este truco de tres segundos...")
 *    y se recorta justo tras "cómo" (10 palabras) via WordBoundary para enlazar en un solo respiro con Beat 01.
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
const AUDIO_DIR = path.join(ROOT, "public", "audio", "s010");
const BEATS_DIR = path.join(AUDIO_DIR, "beats");
const SFX_DIR = path.join(AUDIO_DIR, "sfx");
const MANIFEST_PATH = path.join(ROOT, "src", "shorts", "s010", "s010_manifest.json");

for (const d of [AUDIO_DIR, BEATS_DIR, SFX_DIR, path.dirname(MANIFEST_PATH)]) {
  fs.mkdirSync(d, { recursive: true });
}

const VOICE = "es-ES-AlvaroNeural";
const RATE = "+6%";
const PITCH = "-2Hz";

const BEATS = [
  {
    id: "01_hook_truco_3seg_open",
    act: 1,
    text: "Con este truco de tres segundos, la presión de grupo no te doblega en reuniones.",
    hudTag: "EXPEDIENTE #02 · ANTÍDOTO",
    hudMetric: { label: "TÉCNICA REAL", value: "REGLA 3 SEG", color: "amber" },
    sfx: [
      { file: "sub_boom.wav", offsetSec: 0.0, volume: 0.48 },
      { file: "ding_clinical.wav", offsetSec: 0.22, volume: 0.36 },
    ],
    pauseAfter: 0.08,
  },
  {
    id: "02_trampa_primera_voz",
    act: 1,
    text: "En una sala, el primero que habla con seguridad ancla a toda la mesa.",
    hudTag: "EFECTO ANCLAJE",
    hudMetric: { label: "PRIMERA VOZ", value: "DOMINA LA SALA", color: "red" },
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.38 }],
    pauseAfter: 0.08,
  },
  {
    id: "03_todos_asienten",
    act: 1,
    text: "En segundos, cinco personas asienten seguidas y cae la trampa de Asch.",
    hudTag: "CONTAGIO GRUPAL",
    hudMetric: { label: "ASCH EN VIVO", value: "5 AL UNÍSONO", color: "red" },
    sfx: [{ file: "switch_click.wav", offsetSec: 0.16, volume: 0.48 }],
    pauseAfter: 0.08,
  },
  {
    id: "04_amigdala_secuestro",
    act: 1,
    text: "Si respondes en automático, tu amígdala elige encajar antes que pensar.",
    hudTag: "PILOTO AUTOMÁTICO",
    hudMetric: { label: "REACCIÓN", value: "ENCAJAR > PENSAR", color: "red" },
    sfx: [{ file: "heartbeat.wav", offsetSec: 0.12, volume: 0.52 }],
    pauseAfter: 0.09,
  },
  {
    id: "05_paso1_anota_primero",
    act: 2,
    text: "Aquí entra el truco: antes de escuchar al grupo, anota tu postura.",
    hudTag: "PASO 01 · ANCLA PROPIA",
    hudMetric: { label: "3 SEGUNDOS", value: "ESCRIBE PRIMERO", color: "cyan" },
    sfx: [
      { file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.40 },
      { file: "ding_clinical.wav", offsetSec: 0.24, volume: 0.42 },
    ],
    pauseAfter: 0.08,
  },
  {
    id: "06_una_palabra_basta",
    act: 2,
    text: "Bastan tres palabras en un papel o en tu teléfono antes de opinar.",
    hudTag: "COMPROMISO PRIVADO",
    hudMetric: { label: "3 PALABRAS", value: "TU REFERENCIA", color: "cyan" },
    sfx: [{ file: "switch_click.wav", offsetSec: 0.18, volume: 0.44 }],
    pauseAfter: 0.08,
  },
  {
    id: "07_ciencia_asch_privado",
    act: 2,
    text: "En el experimento de Asch, comprometerte en privado desplomó los errores dos tercios.",
    hudTag: "DATO DE ASCH 1951",
    hudMetric: { label: "EFECTO", value: "-66% PRESIÓN", color: "cyan" },
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.14, volume: 0.50 }],
    pauseAfter: 0.08,
  },
  {
    id: "08_por_que_funciona",
    act: 2,
    text: "¿Por qué? Porque con un registro propio, el grupo no borra tu criterio.",
    hudTag: "ESCUDO COGNITIVO",
    hudMetric: { label: "CEREBRO", value: "REFERENCIA FIJA", color: "amber" },
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.18, volume: 0.40 }],
    pauseAfter: 0.08,
  },
  {
    id: "09_paso2_pausa_3_seg",
    act: 2,
    text: "Paso dos: cuando te toque hablar, regálate tres segundos reales de silencio.",
    hudTag: "PASO 02 · DESACOPLE",
    hudMetric: { label: "PAUSA ACTIVA", value: "1… 2… 3…", color: "amber" },
    sfx: [
      { file: "switch_click.wav", offsetSec: 0.22, volume: 0.46 },
      { file: "electrical_hum.wav", offsetSec: 0.35, volume: 0.22 },
    ],
    pauseAfter: 0.08,
  },
  {
    id: "10_paso3_frase_calma",
    act: 2,
    text: "Y usa una frase neutra sin pelear: «Antes de cerrar, quiero sumar otro ángulo».",
    hudTag: "PASO 03 · FRASE PUENTE",
    hudMetric: { label: "SIN CONFLICTO", value: "«OTRO ÁNGULO»", color: "cyan" },
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.24, volume: 0.44 }],
    pauseAfter: 0.09,
  },
  {
    id: "11_no_atacas_abres",
    act: 3,
    text: "No atacas a nadie ni pareces rebelde: simplemente rompes la unanimidad.",
    hudTag: "EFECTO UNANIMIDAD",
    hudMetric: { label: "CLAVE", value: "CERO CHOQUE", color: "cyan" },
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.38 }],
    pauseAfter: 0.08,
  },
  {
    id: "12_efecto_domino_aliados",
    act: 3,
    text: "Y al instante ocurre la magia de Asch: otros dos en la mesa se atreven a hablar.",
    hudTag: "EFECTO ALIADO",
    hudMetric: { label: "PRESIÓN", value: "37% → 5.5%", color: "cyan" },
    sfx: [
      { file: "sub_boom.wav", offsetSec: 0.14, volume: 0.48 },
      { file: "ding_clinical.wav", offsetSec: 0.34, volume: 0.40 },
    ],
    pauseAfter: 0.08,
  },
  {
    id: "13_probar_proxima_reunion",
    act: 3,
    text: "Pruébalo en tu próxima reunión: anota, respira tres segundos y abre la grieta.",
    hudTag: "PROTOCOLO LISTO",
    hudMetric: { label: "FÓRMULA", value: "ANOTA · 3S · HABLA", color: "amber" },
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.12, volume: 0.48 }],
    pauseAfter: 0.08,
  },
  {
    id: "14_cierre_loop_close",
    act: 3,
    text: "El expediente completo está abajo, para que recuerdes siempre cómo",
    ttsOverrideText:
      "El expediente completo está abajo, para que recuerdes siempre cómo con este truco de tres segundos, la presión de grupo no te doblega en reuniones.",
    keepWordCount: 10,
    hudTag: "EXPEDIENTE #02 COMPLETO",
    hudMetric: { label: "VER DOCUMENTAL", value: "VIDEO ABAJO ↓", color: "amber" },
    sfx: [
      { file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.36 },
      { file: "ding_clinical.wav", offsetSec: 0.30, volume: 0.34 },
    ],
    pauseAfter: 0.02,
  },
];

const RED_WORDS = new Set([
  "presión", "doblega", "trampa", "automático", "amígdala", "encajar",
  "errores", "borra", "pelear", "atacas", "rebelde",
]);
const AMBER_WORDS = new Set([
  "tres", "segundos", "truco", "ancla", "criterio", "silencio",
  "grieta", "expediente", "abajo", "cómo", "reunión", "reuniones",
]);
const CYAN_WORDS = new Set([
  "anota", "postura", "privado", "desplomó", "tercios", "ángulo",
  "rompes", "unanimidad", "magia", "hablar", "respira", "completo",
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

console.log("=== 1/3 Generando locuciones WordBoundary en BUCLE S-010 (es-ES-AlvaroNeural) ===");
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
    videoStaticPath: `renders/s010/${beat.id}.mp4`,
    hudTag: beat.hudTag,
    hudMetric: beat.hudMetric,
    sfx: beat.sfx.map((s) => ({
      file: `audio/s010/sfx/${s.file}`,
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
  code: "S-010",
  title: "El truco de 3 segundos para no caer en la presión de grupo en reuniones reales",
  seamlessLoop: true,
  loopSeam: "...para que recuerdes siempre cómo -> Con este truco de tres segundos, la presión de grupo no te doblega en reuniones.",
  voice: { name: VOICE, rate: RATE, pitch: PITCH },
  fps: 30,
  blenderFps: 24,
  totalDurSec: Number(totalDurSec.toFixed(3)),
  totalFrames30,
  audio: {
    narration: "audio/s010/narration_master.wav",
    bgm: "audio/s010/bgm_dark_ambient.wav",
    bgmVolume: 0.12,
  },
  shots,
  words: allWords,
};

fs.writeFileSync(MANIFEST_PATH, JSON.stringify(manifest, null, 2), "utf8");
console.log(`\nOK Manifiesto guardado: ${MANIFEST_PATH}`);
console.log(`   Total planos: ${shots.length} | Duracion total: ${totalDurSec.toFixed(2)}s | Palabras: ${allWords.length}`);
