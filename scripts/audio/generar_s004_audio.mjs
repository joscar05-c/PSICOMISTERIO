/**
 * generar_s004_audio.mjs — Produce el paquete completo de audio + manifiesto sincronizado
 * en BUCLE INFINITO (Seamless Loop) para el Short 3D S-004:
 * "La trampa del compromiso escalonado: por qué nadie empieza en 450 voltios"
 *
 * REGLAS CRITICAS:
 * 1. Todo se escribe al disco real desde Node.js (ffmpeg siempre via pipe:1 -> fs.writeFileSync).
 * 2. Bucle narrativo exacto: Beat 14 se sintetiza con continuacion real ("...antes del primer paso por que nadie empieza...")
 *    y se recorta justo tras "paso" via WordBoundary para enlazar en un solo respiro con Beat 01!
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
const AUDIO_DIR = path.join(ROOT, "public", "audio", "s004");
const BEATS_DIR = path.join(AUDIO_DIR, "beats");
const SFX_DIR = path.join(AUDIO_DIR, "sfx");
const MANIFEST_PATH = path.join(ROOT, "src", "shorts", "s004", "s004_manifest.json");

for (const d of [AUDIO_DIR, BEATS_DIR, SFX_DIR, path.dirname(MANIFEST_PATH)]) {
  fs.mkdirSync(d, { recursive: true });
}

const VOICE = "es-ES-AlvaroNeural";
const RATE = "+6%";
const PITCH = "-2Hz";

const BEATS = [
  {
    id: "01_hook_450v_open",
    act: 1,
    text: "Por qué nadie empieza en cuatrocientos cincuenta voltios cuando quiere manipularte.",
    hudTag: "EXPEDIENTE #01 · TRAMPA GRADUAL",
    hudMetric: { label: "ESCALADA", value: "15V → 450V", color: "red" },
    sfx: [
      { file: "sub_boom.wav", offsetSec: 0.0, volume: 0.48 },
      { file: "electrical_hum.wav", offsetSec: 0.2, volume: 0.22 },
    ],
    pauseAfter: 0.08,
  },
  {
    id: "02_si_empezara_alto_rechazo",
    act: 1,
    text: "Si pedían la descarga máxima al inicio, todos habrían huido.",
    hudTag: "REACCIÓN INSTANTÁNEA",
    hudMetric: { label: "RECHAZO INICIAL", value: "99%", color: "cyan" },
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.42 }],
    pauseAfter: 0.08,
  },
  {
    id: "03_el_truco_de_los_15v",
    act: 1,
    text: "El truco oscuro de Milgram fue empezar en apenas quince voltios.",
    hudTag: "ESCALÓN 01",
    hudMetric: { label: "INICIO", value: "15 VOLTIOS", color: "cyan" },
    sfx: [
      { file: "switch_click.wav", offsetSec: 0.35, volume: 0.48 },
      { file: "ding_clinical.wav", offsetSec: 0.40, volume: 0.34 },
    ],
    pauseAfter: 0.08,
  },
  {
    id: "04_cosquilleo_inofensivo",
    act: 1,
    text: "Un cosquilleo mínimo donde decir no parecía absurdo.",
    hudTag: "PERCEPCIÓN INICIAL",
    hudMetric: { label: "ALERTA", value: "INOFENSIVO", color: "cyan" },
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.08, volume: 0.30 }],
    pauseAfter: 0.08,
  },
  {
    id: "05_subida_de_15_en_15",
    act: 1,
    text: "Luego subía quince voltios por paso, treinta escalones idénticos.",
    hudTag: "PROGRESIÓN OCULTA",
    hudMetric: { label: "INCREMENTO", value: "+15V / PASO", color: "amber" },
    sfx: [{ file: "switch_cascade.wav", offsetSec: 0.15, volume: 0.46 }],
    pauseAfter: 0.09,
  },
  {
    id: "06_compromiso_escalonado_nombre",
    act: 2,
    text: "Se llama compromiso escalonado o técnica del pie en la puerta.",
    hudTag: "MECANISMO REAL",
    hudMetric: { label: "TÉCNICA", value: "PIE EN LA PUERTA", color: "amber" },
    sfx: [
      { file: "sub_boom.wav", offsetSec: 0.05, volume: 0.50 },
      { file: "whoosh_dark.wav", offsetSec: 0.2, volume: 0.36 },
    ],
    pauseAfter: 0.08,
  },
  {
    id: "07_trampa_de_la_coherencia",
    act: 2,
    text: "Tu cerebro odia contradecirse: si ya aceptaste ciento veinte voltios,",
    hudTag: "SESGO DE COHERENCIA",
    hudMetric: { label: "INERCIA MENTAL", value: "ACTIVA", color: "amber" },
    sfx: [{ file: "switch_cascade.wav", offsetSec: 0.35, volume: 0.44 }],
    pauseAfter: 0.06,
  },
  {
    id: "08_justificar_el_siguiente",
    act: 2,
    text: "¿cómo justificas detenerte justo en ciento treinta y cinco?",
    hudTag: "PUNTO SIN RETORNO",
    hudMetric: { label: "SALTO MÍNIMO", value: "120V → 135V", color: "amber" },
    sfx: [{ file: "heartbeat.wav", offsetSec: 0.1, volume: 0.50 }],
    pauseAfter: 0.09,
  },
  {
    id: "09_parar_es_admitir_error",
    act: 2,
    text: "Parar a mitad del camino te obliga a admitir que ya fallaste.",
    hudTag: "COSTO EMOCIONAL",
    hudMetric: { label: "EGO", value: "BLOQUEADO", color: "red" },
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.08, volume: 0.54 }],
    pauseAfter: 0.08,
  },
  {
    id: "10_cruce_de_linea_sin_notarlo",
    act: 2,
    text: "Y así, paso a paso, cruzas líneas que juraste nunca cruzar.",
    hudTag: "LÍMITE CRUZADO",
    hudMetric: { label: "NIVEL FINAL", value: "450V · XXX", color: "red" },
    sfx: [
      { file: "electrical_hum.wav", offsetSec: 0.05, volume: 0.28 },
      { file: "sub_boom.wav", offsetSec: 0.35, volume: 0.52 },
    ],
    pauseAfter: 0.09,
  },
  {
    id: "11_trampa_cotidiana_ejemplos",
    act: 3,
    text: "Así te atrapan relaciones tóxicas, estafas y trabajos abusivos hoy.",
    hudTag: "EN LA VIDA REAL",
    hudMetric: { label: "TRAMPA", value: "ACTIVA HOY", color: "red" },
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.44 }],
    pauseAfter: 0.08,
  },
  {
    id: "12_siempre_empieza_chico",
    act: 3,
    text: "Nunca empiezan con un abuso, empiezan con un favor diminuto.",
    hudTag: "PRIMERA SEÑAL",
    hudMetric: { label: "ANZUELO", value: "FAVOR DIMINUTO", color: "amber" },
    sfx: [{ file: "heartbeat.wav", offsetSec: 0.12, volume: 0.46 }],
    pauseAfter: 0.08,
  },
  {
    id: "13_antidoto_cortar_en_15v",
    act: 3,
    text: "La regla de oro: corta el patrón en quince voltios, no al final.",
    hudTag: "REGLA DE ORO",
    hudMetric: { label: "ANTÍDOTO", value: "CORTA EN 15V", color: "cyan" },
    sfx: [
      { file: "ding_clinical.wav", offsetSec: 0.08, volume: 0.42 },
      { file: "sub_boom.wav", offsetSec: 0.25, volume: 0.42 },
    ],
    pauseAfter: 0.09,
  },
  {
    id: "14_cierre_loop_close",
    act: 3,
    text: "El expediente completo está abajo, para que reconozcas antes del primer paso",
    ttsOverrideText:
      "El expediente completo está abajo, para que reconozcas antes del primer paso por qué nadie empieza en cuatrocientos cincuenta voltios.",
    keepWordCount: 12,
    hudTag: "EXPEDIENTE #01 COMPLETO",
    hudMetric: { label: "VER DOCUMENTAL", value: "VIDEO ABAJO ↓", color: "amber" },
    sfx: [
      { file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.36 },
      { file: "ding_clinical.wav", offsetSec: 0.35, volume: 0.34 },
    ],
    pauseAfter: 0.02,
  },
];

const RED_WORDS = new Set([
  "cuatrocientos", "cincuenta", "voltios", "manipularte", "descarga", "máxima",
  "fallaste", "cruzas", "líneas", "atrapan", "tóxicas", "estafas", "abusivos",
  "abuso", "gigante", "final",
]);
const AMBER_WORDS = new Set([
  "compromiso", "escalonado", "puerta", "cerebro", "contradecirse", "treinta",
  "escalones", "favor", "diminuto", "oro", "expediente", "abajo", "paso",
]);
const CYAN_WORDS = new Set([
  "yale", "milgram", "quince", "inofensivo", "psicología", "pie",
  "corta", "patrón", "completo", "huido", "oscuro",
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

console.log("=== 1/3 Generando locuciones WordBoundary en BUCLE S-004 (es-ES-AlvaroNeural) ===");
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
    videoStaticPath: `renders/s004/${beat.id}.mp4`,
    hudTag: beat.hudTag,
    hudMetric: beat.hudMetric,
    sfx: beat.sfx.map((s) => ({
      file: `audio/s004/sfx/${s.file}`,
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
generateSwitchClick(path.join(SFX_DIR, "switch_cascade.wav"), 5, 0.18);
generateHeartbeat(path.join(SFX_DIR, "heartbeat.wav"));
generateWhooshDark(path.join(SFX_DIR, "whoosh_dark.wav"));
generateElectricalHum(path.join(SFX_DIR, "electrical_hum.wav"), 1.3);
generateDingClinical(path.join(SFX_DIR, "ding_clinical.wav"));
console.log("  OK BGM circular (seamlessLoop=true) + 7 SFX generados en disco real");

const manifest = {
  code: "S-004",
  title: "La trampa del compromiso escalonado: por qué nadie empieza en 450 voltios",
  seamlessLoop: true,
  loopSeam: "...antes del primer paso -> Por qué nadie empieza en cuatrocientos cincuenta voltios cuando quiere manipularte.",
  voice: { name: VOICE, rate: RATE, pitch: PITCH },
  fps: 30,
  blenderFps: 24,
  totalDurSec: Number(totalDurSec.toFixed(3)),
  totalFrames30,
  audio: {
    narration: "audio/s004/narration_master.wav",
    bgm: "audio/s004/bgm_dark_ambient.wav",
    bgmVolume: 0.12,
  },
  shots,
  words: allWords,
};

fs.writeFileSync(MANIFEST_PATH, JSON.stringify(manifest, null, 2), "utf8");
console.log(`\nOK Manifiesto guardado: ${MANIFEST_PATH}`);
console.log(`   Total planos: ${shots.length} | Duracion total: ${totalDurSec.toFixed(2)}s | Palabras: ${allWords.length}`);
