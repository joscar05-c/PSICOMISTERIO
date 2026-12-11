/**
 * generar_s003_audio.mjs — Produce el paquete completo de audio + manifiesto sincronizado
 * en BUCLE INFINITO (Seamless Loop) para el Short 3D S-003:
 * "Estado Agéntico: el interruptor de piloto automático que apaga tu culpa"
 *
 * REGLAS CRITICAS:
 * 1. Todo se escribe al disco real desde Node.js (ffmpeg siempre via pipe:1 -> fs.writeFileSync).
 * 2. Bucle narrativo exacto: Beat 14 se sintetiza con continuacion real ("...encender en tu cabeza el interruptor...")
 *    y se recorta justo tras "cabeza" via WordBoundary para enlazar en un solo respiro con Beat 01!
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
const AUDIO_DIR = path.join(ROOT, "public", "audio", "s003");
const BEATS_DIR = path.join(AUDIO_DIR, "beats");
const SFX_DIR = path.join(AUDIO_DIR, "sfx");
const MANIFEST_PATH = path.join(ROOT, "src", "shorts", "s003", "s003_manifest.json");

for (const d of [AUDIO_DIR, BEATS_DIR, SFX_DIR, path.dirname(MANIFEST_PATH)]) {
  fs.mkdirSync(d, { recursive: true });
}

const VOICE = "es-ES-AlvaroNeural";
const RATE = "+6%";
const PITCH = "-2Hz";

const BEATS = [
  {
    id: "01_hook_interruptor_open",
    act: 1,
    text: "El interruptor de piloto automático que apaga tu culpa en segundos.",
    hudTag: "EXPEDIENTE #01 · ESTADO AGÉNTICO",
    hudMetric: { label: "CULPA MORAL", value: "APAGADA", color: "cyan" },
    sfx: [
      { file: "switch_click.wav", offsetSec: 0.12, volume: 0.50 },
      { file: "sub_boom.wav", offsetSec: 0.16, volume: 0.48 },
    ],
    pauseAfter: 0.08,
  },
  {
    id: "02_milgram_pregunta",
    act: 1,
    text: "Tras el experimento de Yale, Stanley Milgram se hizo una pregunta.",
    hudTag: "YALE · 1961",
    hudMetric: { label: "INVESTIGACIÓN", value: "MILGRAM", color: "amber" },
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.05, volume: 0.34 }],
    pauseAfter: 0.08,
  },
  {
    id: "03_gente_normal_no_monstruos",
    act: 1,
    text: "¿Cómo gente común y empática pudo aplicar cuatrocientos cincuenta voltios?",
    hudTag: "LA PARADOJA",
    hudMetric: { label: "DESCARGA MÁXIMA", value: "450V · 65%", color: "red" },
    sfx: [
      { file: "heartbeat.wav", offsetSec: 0.1, volume: 0.48 },
      { file: "electrical_hum.wav", offsetSec: 1.4, volume: 0.24 },
    ],
    pauseAfter: 0.09,
  },
  {
    id: "04_dos_estados_cerebro",
    act: 1,
    text: "Descubrió que tu mente opera en dos modos completamente opuestos.",
    hudTag: "DUALIDAD MENTAL",
    hudMetric: { label: "ESTADOS", value: "2 MODOS", color: "cyan" },
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.44 }],
    pauseAfter: 0.08,
  },
  {
    id: "05_modo_autonomo",
    act: 1,
    text: "En modo autónomo decides tú y sientes cada consecuencia moral.",
    hudTag: "MODO 01 · AUTÓNOMO",
    hudMetric: { label: "CONCIENCIA", value: "ACTIVA", color: "amber" },
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.08, volume: 0.36 }],
    pauseAfter: 0.09,
  },
  {
    id: "06_cambio_estado_switch",
    act: 2,
    text: "Pero frente a una autoridad legítima ocurre un cambio silencioso.",
    hudTag: "DETONANTE OCULTO",
    hudMetric: { label: "CAMBIO", value: "ACTIVADO", color: "cyan" },
    sfx: [
      { file: "switch_click.wav", offsetSec: 1.5, volume: 0.56 },
      { file: "sub_boom.wav", offsetSec: 1.54, volume: 0.52 },
    ],
    pauseAfter: 0.08,
  },
  {
    id: "07_estado_agentico_definicion",
    act: 2,
    text: "Entras en estado agéntico y te ves como un simple instrumento.",
    hudTag: "MODO 02 · AGÉNTICO",
    hudMetric: { label: "ROL PERCIBIDO", value: "INSTRUMENTO", color: "cyan" },
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.42 }],
    pauseAfter: 0.08,
  },
  {
    id: "08_transferencia_responsabilidad",
    act: 2,
    text: "Tu cerebro transfiere toda la culpa hacia quien da la orden.",
    hudTag: "MECANISMO CEREBRAL",
    hudMetric: { label: "RESPONSABILIDAD", value: "DELEGADA", color: "red" },
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.1, volume: 0.52 }],
    pauseAfter: 0.08,
  },
  {
    id: "09_frase_clasica_sujeto",
    act: 2,
    text: "Por eso los voluntarios repetían: yo solo cumplía órdenes.",
    hudTag: "REGISTRO YALE",
    hudMetric: { label: "EXCUSA CLÁSICA", value: "«SOLO ÓRDENES»", color: "amber" },
    sfx: [{ file: "heartbeat.wav", offsetSec: 0.12, volume: 0.48 }],
    pauseAfter: 0.09,
  },
  {
    id: "10_paradoja_estres_cuerpo",
    act: 2,
    text: "Aunque su cuerpo temblaba de estrés, su mente seguía obedeciendo.",
    hudTag: "CONFLICTO INTERNO",
    hudMetric: { label: "ESTRÉS FÍSICO", value: "CRÍTICO", color: "red" },
    sfx: [
      { file: "electrical_hum.wav", offsetSec: 0.1, volume: 0.28 },
      { file: "switch_click.wav", offsetSec: 1.6, volume: 0.50 },
    ],
    pauseAfter: 0.09,
  },
  {
    id: "11_ejemplo_cotidiano_oficina",
    act: 3,
    text: "Hoy ese interruptor se enciende en oficinas, redes y grupos.",
    hudTag: "VIDA COTIDIANA",
    hudMetric: { label: "PILOTO AUTOMÁTICO", value: "ACTIVO HOY", color: "amber" },
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.42 }],
    pauseAfter: 0.08,
  },
  {
    id: "12_como_romperlo_pausa",
    act: 3,
    text: "Para romperlo haz una pausa de cinco segundos y pregúntate:",
    hudTag: "ANTÍDOTO PRÁCTICO",
    hudMetric: { label: "REGLA", value: "PAUSA 5 SEG", color: "amber" },
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.08, volume: 0.42 }],
    pauseAfter: 0.08,
  },
  {
    id: "13_pregunta_antidoto",
    act: 3,
    text: "Si nadie me lo pidiera hoy, ¿haría esto por decisión propia?",
    hudTag: "TEST DE CONCIENCIA",
    hudMetric: { label: "CONTROL", value: "RECUPERADO", color: "amber" },
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.08, volume: 0.46 }],
    pauseAfter: 0.09,
  },
  {
    id: "14_cierre_loop_close",
    act: 3,
    text: "El expediente completo está abajo, por si hoy alguien intenta encender en tu cabeza",
    ttsOverrideText:
      "El expediente completo está abajo, por si hoy alguien intenta encender en tu cabeza el interruptor de piloto automático.",
    keepWordCount: 14,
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
  "apaga", "culpa", "cuatrocientos", "cincuenta", "voltios", "opuestos",
  "órdenes", "temblaba", "estrés", "obedeciendo", "romperlo", "encender",
]);
const AMBER_WORDS = new Set([
  "piloto", "automático", "autónomo", "decides", "moral", "repetían",
  "oficinas", "pausa", "cinco", "segundos", "decisión", "propia",
  "expediente", "abajo", "hoy",
]);
const CYAN_WORDS = new Set([
  "interruptor", "yale", "milgram", "experimento", "autoridad", "legítima",
  "estado", "agéntico", "instrumento", "cerebro", "transfiere", "cabeza",
  "completo",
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

console.log("=== 1/3 Generando locuciones WordBoundary en BUCLE S-003 (es-ES-AlvaroNeural) ===");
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
    videoStaticPath: `renders/s003/${beat.id}.mp4`,
    hudTag: beat.hudTag,
    hudMetric: beat.hudMetric,
    sfx: beat.sfx.map((s) => ({
      file: `audio/s003/sfx/${s.file}`,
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
  code: "S-003",
  title: "Estado Agéntico: el interruptor de piloto automático que apaga tu culpa",
  seamlessLoop: true,
  loopSeam: "...encender en tu cabeza -> El interruptor de piloto automático que apaga tu culpa en segundos.",
  voice: { name: VOICE, rate: RATE, pitch: PITCH },
  fps: 30,
  blenderFps: 24,
  totalDurSec: Number(totalDurSec.toFixed(3)),
  totalFrames30,
  audio: {
    narration: "audio/s003/narration_master.wav",
    bgm: "audio/s003/bgm_dark_ambient.wav",
    bgmVolume: 0.12,
  },
  shots,
  words: allWords,
};

fs.writeFileSync(MANIFEST_PATH, JSON.stringify(manifest, null, 2), "utf8");
console.log(`\nOK Manifiesto guardado: ${MANIFEST_PATH}`);
console.log(`   Total planos: ${shots.length} | Duracion total: ${totalDurSec.toFixed(2)}s | Palabras: ${allWords.length}`);
