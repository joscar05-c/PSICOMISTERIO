/**
 * generar_s009_audio.mjs — Produce el paquete completo de audio + manifiesto sincronizado
 * en BUCLE INFINITO (Seamless Loop) para el Short 3D S-009 (Satelite #4 de L-02):
 * "Influencia normativa vs. informativa: ¿dudas de tus ojos o solo temes quedar mal?"
 *
 * REGLAS CRITICAS:
 * 1. Todo se escribe al disco real desde Node.js (ffmpeg siempre via pipe:1 -> fs.writeFileSync).
 * 2. Bucle narrativo exacto: Beat 14 se sintetiza con continuacion real
 *    ("...para que te preguntes cuando cedes ante un grupo...") y se recorta justo tras "preguntes"
 *    via WordBoundary para enlazar en un solo respiro con Beat 01.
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
const AUDIO_DIR = path.join(ROOT, "public", "audio", "s009");
const BEATS_DIR = path.join(AUDIO_DIR, "beats");
const SFX_DIR = path.join(AUDIO_DIR, "sfx");
const MANIFEST_PATH = path.join(ROOT, "src", "shorts", "s009", "s009_manifest.json");

for (const d of [AUDIO_DIR, BEATS_DIR, SFX_DIR, path.dirname(MANIFEST_PATH)]) {
  fs.mkdirSync(d, { recursive: true });
}

const VOICE = "es-ES-AlvaroNeural";
const RATE = "+6%";
const PITCH = "-2Hz";

const BEATS = [
  {
    id: "01_hook_dos_fuerzas_open",
    act: 1,
    text: "Cuando cedes ante un grupo, ¿dudas de tus ojos o solo temes quedar mal?",
    hudTag: "EXPEDIENTE #02 · ASCH 1951",
    hudMetric: { label: "DOS FUERZAS", value: "OJO VS MIEDO", color: "amber" },
    sfx: [
      { file: "sub_boom.wav", offsetSec: 0.0, volume: 0.48 },
      { file: "ding_clinical.wav", offsetSec: 0.24, volume: 0.34 },
    ],
    pauseAfter: 0.08,
  },
  {
    id: "02_dos_motores_ocultos",
    act: 1,
    text: "En psicología social existen dos motores distintos que doblan tu criterio.",
    hudTag: "DEUTSCH & GERARD 1955",
    hudMetric: { label: "CONFORMIDAD", value: "2 MOTORES", color: "cyan" },
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.38 }],
    pauseAfter: 0.08,
  },
  {
    id: "03_influencia_informativa",
    act: 1,
    text: "El primero es la influencia informativa: miras al grupo buscando la verdad.",
    hudTag: "MOTOR 01 · VERDAD",
    hudMetric: { label: "INFORMATIVA", value: "¿QUÉ ES REAL?", color: "cyan" },
    sfx: [{ file: "switch_click.wav", offsetSec: 0.16, volume: 0.46 }],
    pauseAfter: 0.08,
  },
  {
    id: "04_ejemplo_restaurante",
    act: 1,
    text: "Como cuando ves una fila enorme en un restaurante y asumes que es mejor.",
    hudTag: "EN LA VIDA REAL",
    hudMetric: { label: "ATAJO MENTAL", value: "PRUEBA SOCIAL", color: "cyan" },
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.36 }],
    pauseAfter: 0.08,
  },
  {
    id: "05_duda_sincera",
    act: 1,
    text: "Ahí cambias de opinión de verdad, porque crees que los demás saben más.",
    hudTag: "CONVICCIÓN REAL",
    hudMetric: { label: "TU CEREBRO", value: "«ELLOS SABEN»", color: "cyan" },
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.22, volume: 0.40 }],
    pauseAfter: 0.09,
  },
  {
    id: "06_influencia_normativa",
    act: 2,
    text: "Pero el segundo motor es mucho más oscuro: la influencia normativa.",
    hudTag: "MOTOR 02 · MIEDO",
    hudMetric: { label: "NORMATIVA", value: "NO QUEDAR MAL", color: "red" },
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.06, volume: 0.56 }],
    pauseAfter: 0.08,
  },
  {
    id: "07_sabes_que_mienten",
    act: 2,
    text: "Aquí sabes perfectamente que el grupo se equivoca… pero igual dices que sí.",
    hudTag: "ASCH 1951 · SALA",
    hudMetric: { label: "PRESIÓN GRUPAL", value: "SÍ POR FUERA", color: "red" },
    sfx: [{ file: "heartbeat.wav", offsetSec: 0.14, volume: 0.50 }],
    pauseAfter: 0.08,
  },
  {
    id: "08_prueba_en_privado",
    act: 2,
    text: "¿Cómo lo demostró Solomon Asch? Hizo una variación brutal en su laboratorio.",
    hudTag: "PRUEBA DECISIVA",
    hudMetric: { label: "VARIACIÓN", value: "VOTO PRIVADO", color: "amber" },
    sfx: [{ file: "switch_click.wav", offsetSec: 0.18, volume: 0.48 }],
    pauseAfter: 0.08,
  },
  {
    id: "09_desplome_privado",
    act: 2,
    text: "Cuando escribieron su respuesta en secreto, los errores cayeron dos tercios.",
    hudTag: "SIN MIRADAS ENCIMA",
    hudMetric: { label: "ERRORES", value: "-66% EN SECRETO", color: "cyan" },
    sfx: [
      { file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.42 },
      { file: "ding_clinical.wav", offsetSec: 0.36, volume: 0.44 },
    ],
    pauseAfter: 0.09,
  },
  {
    id: "10_no_dudaban_temian",
    act: 2,
    text: "La mayoría nunca dudó de sus ojos: solo tenía pánico a quedarse sola.",
    hudTag: "DIAGNÓSTICO REAL",
    hudMetric: { label: "NO ERA DUDA", value: "ERA RECHAZO", color: "red" },
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.12, volume: 0.52 }],
    pauseAfter: 0.08,
  },
  {
    id: "11_senales_cerebro",
    act: 3,
    text: "Tu cerebro procesa el rechazo social casi igual que el dolor físico.",
    hudTag: "NEUROCIENCIA fMRI",
    hudMetric: { label: "AMÍGDALA", value: "DOLOR SOCIAL", color: "red" },
    sfx: [
      { file: "heartbeat.wav", offsetSec: 0.10, volume: 0.54 },
      { file: "electrical_hum.wav", offsetSec: 0.25, volume: 0.26 },
    ],
    pauseAfter: 0.08,
  },
  {
    id: "12_test_papel_cerrado",
    act: 3,
    text: "Por eso usa este filtro: pregúntate qué responderías si nadie te escuchara.",
    hudTag: "ANTÍDOTO PRÁCTICO",
    hudMetric: { label: "FILTRO RÁPIDO", value: "¿Y EN SECRETO?", color: "amber" },
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.18, volume: 0.42 }],
    pauseAfter: 0.08,
  },
  {
    id: "13_si_cambia_respuesta",
    act: 3,
    text: "Si tu postura cambia al quitar las miradas, no aprendes: estás cediendo.",
    hudTag: "REGLA DE ORO",
    hudMetric: { label: "TU BRÚJULA", value: "CRITERIO PROPIO", color: "cyan" },
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.14, volume: 0.48 }],
    pauseAfter: 0.08,
  },
  {
    id: "14_cierre_loop_close",
    act: 3,
    text: "El expediente completo está abajo, para que te preguntes",
    ttsOverrideText:
      "El expediente completo está abajo, para que te preguntes cuando cedes ante un grupo, ¿dudas de tus ojos o solo temes quedar mal?",
    keepWordCount: 9,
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
  "mal", "temes", "oscuro", "normativa", "equivoca", "pánico", "sola",
  "rechazo", "dolor", "físico", "cediendo", "errores",
]);
const AMBER_WORDS = new Set([
  "grupo", "criterio", "asch", "brutal", "filtro", "pregúntate", "preguntes",
  "miradas", "expediente", "abajo", "dos", "tercios",
]);
const CYAN_WORDS = new Set([
  "ojos", "informativa", "verdad", "secreto", "cayeron", "saben",
  "aprendes", "completo", "cambia", "postura", "escuchara",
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

console.log("=== 1/3 Generando locuciones WordBoundary en BUCLE S-009 (es-ES-AlvaroNeural) ===");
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
    videoStaticPath: `renders/s009/${beat.id}.mp4`,
    hudTag: beat.hudTag,
    hudMetric: beat.hudMetric,
    sfx: beat.sfx.map((s) => ({
      file: `audio/s009/sfx/${s.file}`,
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
  code: "S-009",
  title: "Influencia normativa vs. informativa: ¿dudas de tus ojos o solo temes quedar mal?",
  seamlessLoop: true,
  loopSeam: "...para que te preguntes -> Cuando cedes ante un grupo, ¿dudas de tus ojos o solo temes quedar mal?",
  voice: { name: VOICE, rate: RATE, pitch: PITCH },
  fps: 30,
  blenderFps: 24,
  totalDurSec: Number(totalDurSec.toFixed(3)),
  totalFrames30,
  audio: {
    narration: "audio/s009/narration_master.wav",
    bgm: "audio/s009/bgm_dark_ambient.wav",
    bgmVolume: 0.12,
  },
  shots,
  words: allWords,
};

fs.writeFileSync(MANIFEST_PATH, JSON.stringify(manifest, null, 2), "utf8");
console.log(`\nOK Manifiesto guardado: ${MANIFEST_PATH}`);
console.log(`   Total planos: ${shots.length} | Duracion total: ${totalDurSec.toFixed(2)}s | Palabras: ${allWords.length}`);
