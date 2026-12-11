/**
 * generar_s005_audio.mjs — Produce el paquete completo de audio + manifiesto sincronizado
 * en BUCLE INFINITO (Seamless Loop) para el Short 3D S-005:
 * "El truco de la bata blanca que duplicó la obediencia (y sigue activo hoy)"
 *
 * REGLAS CRITICAS:
 * 1. Todo se escribe al disco real desde Node.js (ffmpeg siempre via pipe:1 -> fs.writeFileSync).
 * 2. Bucle narrativo exacto: Beat 14 se sintetiza con continuacion real ("...detectes al instante el truco de la bata blanca.")
 *    y se recorta justo tras "instante" via WordBoundary para enlazar en un solo respiro con Beat 01!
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
const AUDIO_DIR = path.join(ROOT, "public", "audio", "s005");
const BEATS_DIR = path.join(AUDIO_DIR, "beats");
const SFX_DIR = path.join(AUDIO_DIR, "sfx");
const MANIFEST_PATH = path.join(ROOT, "src", "shorts", "s005", "s005_manifest.json");

for (const d of [AUDIO_DIR, BEATS_DIR, SFX_DIR, path.dirname(MANIFEST_PATH)]) {
  fs.mkdirSync(d, { recursive: true });
}

const VOICE = "es-ES-AlvaroNeural";
const RATE = "+6%";
const PITCH = "-2Hz";

const BEATS = [
  {
    id: "01_hook_bata_open",
    act: 1,
    text: "El truco de la bata blanca que triplicó la obediencia en Yale.",
    hudTag: "EXPEDIENTE #01 · SÍMBOLO OCULTO",
    hudMetric: { label: "IMPACTO BATA", value: "3× OBEDIENCIA", color: "cyan" },
    sfx: [
      { file: "sub_boom.wav", offsetSec: 0.0, volume: 0.48 },
      { file: "ding_clinical.wav", offsetSec: 0.25, volume: 0.34 },
    ],
    pauseAfter: 0.08,
  },
  {
    id: "02_variacion_secreta_milgram",
    act: 1,
    text: "Pocos conocen la variación más reveladora del experimento de Milgram.",
    hudTag: "VARIACIÓN #13 · YALE",
    hudMetric: { label: "PRUEBA OCULTA", value: "EXP. #13", color: "amber" },
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.40 }],
    pauseAfter: 0.08,
  },
  {
    id: "03_con_bata_65pct",
    act: 1,
    text: "Con un investigador en bata blanca, el sesenta y cinco por ciento obedeció.",
    hudTag: "CON BATA BLANCA",
    hudMetric: { label: "OBEDIENCIA", value: "65%", color: "red" },
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.15, volume: 0.52 }],
    pauseAfter: 0.08,
  },
  {
    id: "04_cambio_de_ropa_comun",
    act: 1,
    text: "Pero Milgram hizo un cambio mínimo: quitó la bata y el título.",
    hudTag: "VARIABLE AISLADA",
    hudMetric: { label: "CAMBIO", value: "SIN BATA", color: "cyan" },
    sfx: [{ file: "switch_click.wav", offsetSec: 1.4, volume: 0.50 }],
    pauseAfter: 0.08,
  },
  {
    id: "05_mismas_ordenes_sin_bata",
    act: 1,
    text: "Un hombre común con ropa normal dio exactamente las mismas órdenes.",
    hudTag: "MISMO GUION",
    hudMetric: { label: "AUTORIDAD", value: "NINGUNA", color: "amber" },
    sfx: [{ file: "heartbeat.wav", offsetSec: 0.1, volume: 0.46 }],
    pauseAfter: 0.08,
  },
  {
    id: "06_desplome_65_a_20",
    act: 2,
    text: "La obediencia se desplomó del sesenta y cinco al veinte por ciento.",
    hudTag: "CAÍDA BRUTAL",
    hudMetric: { label: "DESPLOME", value: "65% → 20%", color: "cyan" },
    sfx: [
      { file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.46 },
      { file: "sub_boom.wav", offsetSec: 0.45, volume: 0.56 },
    ],
    pauseAfter: 0.09,
  },
  {
    id: "07_no_obedecian_razon",
    act: 2,
    text: "No obedecían el argumento, obedecían el disfraz de autoridad.",
    hudTag: "REVELACIÓN",
    hudMetric: { label: "CONTROL REAL", value: "EL DISFRAZ", color: "amber" },
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.1, volume: 0.38 }],
    pauseAfter: 0.08,
  },
  {
    id: "08_atajo_cerebral_evolutivo",
    act: 2,
    text: "Tu cerebro usa un atajo llamado sesgo de autoridad.",
    hudTag: "ATAJO MENTAL",
    hudMetric: { label: "SESGO", value: "AUTORIDAD", color: "cyan" },
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.40 }],
    pauseAfter: 0.08,
  },
  {
    id: "09_traje_uniforme_insignia",
    act: 2,
    text: "Ante una bata, un uniforme o un título, tu sentido crítico baja.",
    hudTag: "SEÑALES DE PODER",
    hudMetric: { label: "SENTIDO CRÍTICO", value: "EN PAUSA", color: "amber" },
    sfx: [{ file: "heartbeat.wav", offsetSec: 0.15, volume: 0.48 }],
    pauseAfter: 0.08,
  },
  {
    id: "10_donde_esta_hoy",
    act: 2,
    text: "Hoy esa bata blanca sigue viva en anuncios, redes y gurús.",
    hudTag: "HOY EN DÍA",
    hudMetric: { label: "ACTIVO EN", value: "REDES Y TV", color: "red" },
    sfx: [
      { file: "sub_boom.wav", offsetSec: 0.08, volume: 0.50 },
      { file: "electrical_hum.wav", offsetSec: 0.25, volume: 0.22 },
    ],
    pauseAfter: 0.08,
  },
  {
    id: "11_ejemplo_cotidiano_falso_experto",
    act: 3,
    text: "Basta un fondo elegante, traje caro o jerga técnica para convencerte.",
    hudTag: "EFECTO HALO",
    hudMetric: { label: "TRAMPA", value: "IMAGEN > DATOS", color: "red" },
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.42 }],
    pauseAfter: 0.08,
  },
  {
    id: "12_como_protegerte_separa",
    act: 3,
    text: "Para blindarte, separa siempre el mensaje de quien lo dice.",
    hudTag: "ANTÍDOTO MENTAL",
    hudMetric: { label: "REGLA", value: "SEPARA EL MENSAJE", color: "amber" },
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.08, volume: 0.40 }],
    pauseAfter: 0.08,
  },
  {
    id: "13_pregunta_sin_disfraz",
    act: 3,
    text: "Pregúntate: si lo dijera un extraño sin título, ¿lo creería?",
    hudTag: "FILTRO CRÍTICO",
    hudMetric: { label: "TEST", value: "¿SIN TÍTULO VALE?", color: "cyan" },
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.1, volume: 0.46 }],
    pauseAfter: 0.09,
  },
  {
    id: "14_cierre_loop_close",
    act: 3,
    text: "El expediente completo está abajo, para que la próxima vez detectes al instante",
    ttsOverrideText:
      "El expediente completo está abajo, para que la próxima vez detectes al instante el truco de la bata blanca.",
    keepWordCount: 13,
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
  "triplicó", "sesenta", "cinco", "obedeció", "desplomó", "órdenes",
  "disfraz", "anuncios", "gurús", "traje", "caro", "convencerte",
]);
const AMBER_WORDS = new Set([
  "bata", "blanca", "truco", "título", "uniforme", "crítico",
  "blindarte", "separa", "mensaje", "expediente", "abajo", "hoy",
]);
const CYAN_WORDS = new Set([
  "yale", "milgram", "experimento", "obediencia", "veinte", "cerebro",
  "sesgo", "autoridad", "extraño", "creería", "instante", "completo",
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

console.log("=== 1/3 Generando locuciones WordBoundary en BUCLE S-005 (es-ES-AlvaroNeural) ===");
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
    videoStaticPath: `renders/s005/${beat.id}.mp4`,
    hudTag: beat.hudTag,
    hudMetric: beat.hudMetric,
    sfx: beat.sfx.map((s) => ({
      file: `audio/s005/sfx/${s.file}`,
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
  code: "S-005",
  title: "El truco de la bata blanca que duplicó la obediencia (y sigue activo hoy)",
  seamlessLoop: true,
  loopSeam: "...detectes al instante -> El truco de la bata blanca que triplicó la obediencia en Yale.",
  voice: { name: VOICE, rate: RATE, pitch: PITCH },
  fps: 30,
  blenderFps: 24,
  totalDurSec: Number(totalDurSec.toFixed(3)),
  totalFrames30,
  audio: {
    narration: "audio/s005/narration_master.wav",
    bgm: "audio/s005/bgm_dark_ambient.wav",
    bgmVolume: 0.12,
  },
  shots,
  words: allWords,
};

fs.writeFileSync(MANIFEST_PATH, JSON.stringify(manifest, null, 2), "utf8");
console.log(`\nOK Manifiesto guardado: ${MANIFEST_PATH}`);
console.log(`   Total planos: ${shots.length} | Duracion total: ${totalDurSec.toFixed(2)}s | Palabras: ${allWords.length}`);
