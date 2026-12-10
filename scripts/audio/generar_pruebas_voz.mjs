/**
 * generar_pruebas_voz.mjs — Genera las 4 muestras de voz cinematografica de PsicoMisterio
 * directamente en disco real: C:\laragon\www\PSICOMISTERIO\out\voice-tests\
 */

import fs from "node:fs";
import path from "node:path";
import { synthesizeToDisk } from "./tts_engine.mjs";

const OUT_DIR = "C:\\laragon\\www\\PSICOMISTERIO\\out\\voice-tests";
fs.mkdirSync(OUT_DIR, { recursive: true });

const SAMPLE_TEXT =
  "Cuarenta psiquiatras juraron que menos del uno por ciento llegaría hasta el final. " +
  "En realidad, el sesenta y cinco por ciento presionó la descarga máxima, " +
  "solo porque un desconocido con bata blanca se lo pidió.";

const CANDIDATES = [
  { label: "01_jorge_mx_grave", voice: "es-MX-JorgeNeural", rate: "+6%", pitch: "-3Hz" },
  { label: "02_gonzalo_co_documental", voice: "es-CO-GonzaloNeural", rate: "+7%", pitch: "-2Hz" },
  { label: "03_alvaro_es_misterio", voice: "es-ES-AlvaroNeural", rate: "+6%", pitch: "-2Hz" },
  { label: "04_tomas_ar_intenso", voice: "es-AR-TomasNeural", rate: "+6%", pitch: "-2Hz" },
];

const results = [];
for (const c of CANDIDATES) {
  const outMp3Path = path.join(OUT_DIR, `${c.label}.mp3`);
  const res = synthesizeToDisk({
    text: SAMPLE_TEXT,
    voice: c.voice,
    rate: c.rate,
    pitch: c.pitch,
    outMp3Path,
  });
  console.log(`OK ${c.label} (${c.voice}) -> ${res.bytes} bytes, ${res.words.length} WordBoundary -> ${outMp3Path}`);
  results.push({
    ...c,
    bytes: res.bytes,
    word_count: res.words.length,
    sample_words: res.words.slice(0, 6),
  });
}

const manifestPath = path.join(OUT_DIR, "voice_candidates_manifest.json");
fs.writeFileSync(manifestPath, JSON.stringify(results, null, 2), "utf8");
console.log(`OK Manifest: ${manifestPath}`);
