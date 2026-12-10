/**
 * sound_designer.mjs — Sintetizador procedural 0% copyright (Node.js) para PsicoMisterio.
 * Genera BGM Dark Ambient Noir y SFX cinematograficos en WAV 44.1kHz 16-bit directo a disco real.
 */

import fs from "node:fs";
import path from "node:path";

const SR = 44100;

function writeWavStereo(outPath, left, right) {
  fs.mkdirSync(path.dirname(outPath), { recursive: true });
  const numSamples = left.length;
  const numChannels = 2;
  const bytesPerSample = 2;
  const dataSize = numSamples * numChannels * bytesPerSample;
  const buf = Buffer.alloc(44 + dataSize);

  buf.write("RIFF", 0);
  buf.writeUInt32LE(36 + dataSize, 4);
  buf.write("WAVE", 8);
  buf.write("fmt ", 12);
  buf.writeUInt32LE(16, 16);
  buf.writeUInt16LE(1, 20); // PCM
  buf.writeUInt16LE(numChannels, 22);
  buf.writeUInt32LE(SR, 24);
  buf.writeUInt32LE(SR * numChannels * bytesPerSample, 28);
  buf.writeUInt16LE(numChannels * bytesPerSample, 32);
  buf.writeUInt16LE(16, 34);
  buf.write("data", 36);
  buf.writeUInt32LE(dataSize, 40);

  let offset = 44;
  for (let i = 0; i < numSamples; i++) {
    const l = Math.max(-1, Math.min(1, left[i]));
    const r = Math.max(-1, Math.min(1, right[i]));
    buf.writeInt16LE(Math.round(l * 32767), offset);
    buf.writeInt16LE(Math.round(r * 32767), offset + 2);
    offset += 4;
  }
  fs.writeFileSync(outPath, buf);
}

// Pseudo-random determinista para reproducibilidad
function makeRng(seed = 1961) {
  let s = seed >>> 0;
  return () => {
    s = (1664525 * s + 1013904223) >>> 0;
    return (s / 0xffffffff) * 2 - 1;
  };
}

/**
 * BGM Dark Ambient Noir Psicologico (D menor tenso, pulso sutil de 76 BPM, pads evolutivos).
 * Si seamlessLoop=true, genera 1.5s extra y aplica crossfade circular para bucle infinito sin saltos ni silencios.
 */
export function generateDarkAmbientBgm(outPath, durationSec, { seamlessLoop = false } = {}) {
  const xfadeSec = seamlessLoop ? 1.5 : 0;
  const totalGenSec = durationSec + xfadeSec;
  const nGen = Math.ceil(totalGenSec * SR);
  const nOut = Math.ceil(durationSec * SR);
  const rawL = new Float32Array(nGen);
  const rawR = new Float32Array(nGen);
  const rng = makeRng(seamlessLoop ? 1962 : 1961);

  // Filtro paso bajo simple para ruido atmosferico
  let lpL = 0;
  let lpR = 0;

  // Frecuencias base en D menor noir: D1(36.71), D2(73.42), A2(110.0), F3(174.61), Eb3(155.56 tension)
  const bpm = 76;
  const beatPeriod = 60 / bpm;

  for (let i = 0; i < nGen; i++) {
    const t = i / SR;
    const progress = Math.min(1, t / durationSec);

    const fadeIn = seamlessLoop ? 1.0 : Math.min(1, t / 0.4);
    const fadeOut = seamlessLoop ? 1.0 : Math.min(1, (durationSec - t) / 1.2);
    const env = Math.max(0, fadeIn * fadeOut);

    const lfo1 = 0.65 + 0.35 * Math.sin(2 * Math.PI * 0.11 * t);
    const lfo2 = 0.5 + 0.5 * Math.sin(2 * Math.PI * 0.07 * t + 1.1);
    const sub =
      0.34 * Math.sin(2 * Math.PI * 36.71 * t) +
      0.24 * Math.sin(2 * Math.PI * 73.42 * t + 0.3 * Math.sin(2 * Math.PI * 0.18 * t));

    const padL =
      0.14 * lfo1 * Math.sin(2 * Math.PI * 110.0 * t) +
      0.11 * lfo2 * Math.sin(2 * Math.PI * 146.83 * t) +
      0.08 * (0.4 + 0.6 * progress) * Math.sin(2 * Math.PI * 174.61 * t);
    const padR =
      0.14 * lfo1 * Math.sin(2 * Math.PI * 110.35 * t + 0.7) +
      0.11 * lfo2 * Math.sin(2 * Math.PI * 146.4 * t + 1.2) +
      0.08 * (0.4 + 0.6 * progress) * Math.sin(2 * Math.PI * 155.56 * t + 0.5);

    const beatPhase = (t % beatPeriod) / beatPeriod;
    const pulseEnv = Math.exp(-beatPhase * 11.0);
    const pulseIntensity = 0.16 + 0.14 * Math.sin(Math.PI * progress);
    const pulse = pulseIntensity * pulseEnv * Math.sin(2 * Math.PI * 55.0 * t);

    lpL = lpL * 0.985 + rng() * 0.015;
    lpR = lpR * 0.985 + rng() * 0.015;

    const climaxWin = Math.max(0, Math.sin(Math.PI * Math.max(0, Math.min(1, (progress - 0.35) / 0.55))));
    const eerie = 0.045 * climaxWin * Math.sin(2 * Math.PI * 440.0 * t + 1.5 * Math.sin(2 * Math.PI * 0.35 * t));

    rawL[i] = Math.tanh((sub + padL + pulse + lpL * 0.35 + eerie) * env * 0.85);
    rawR[i] = Math.tanh((sub + padR + pulse + lpR * 0.35 - eerie * 0.7) * env * 0.85);
  }

  if (!seamlessLoop) {
    writeWavStereo(outPath, rawL, rawR);
    return;
  }

  // Crossfade circular de xfadeSec entre la cola extra y el inicio para bucle 100% continuo
  const xSamples = nGen - nOut;
  const L = new Float32Array(nOut);
  const R = new Float32Array(nOut);
  for (let i = 0; i < nOut; i++) {
    if (i < xSamples) {
      const w = i / xSamples; // 0 -> 1
      const fadeInW = Math.sin(w * Math.PI * 0.5);
      const fadeOutW = Math.cos(w * Math.PI * 0.5);
      L[i] = rawL[i] * fadeInW + rawL[nOut + i] * fadeOutW;
      R[i] = rawR[i] * fadeInW + rawR[nOut + i] * fadeOutW;
    } else {
      L[i] = rawL[i];
      R[i] = rawR[i];
    }
  }
  writeWavStereo(outPath, L, R);
}

/**
 * SFX: Sub Boom cinematografico (impacto grave para revelaciones y cambios de acto).
 */
export function generateSubBoom(outPath) {
  const dur = 1.15;
  const n = Math.ceil(dur * SR);
  const L = new Float32Array(n);
  const R = new Float32Array(n);
  const rng = makeRng(450);
  let phase = 0;
  let lp = 0;

  for (let i = 0; i < n; i++) {
    const t = i / SR;
    const freq = 115 * Math.exp(-t * 4.2) + 32;
    phase += (2 * Math.PI * freq) / SR;
    const env = Math.min(1, t / 0.008) * Math.exp(-t * 3.1);
    const punch = Math.exp(-t * 28.0) * Math.sin(2 * Math.PI * 180 * t);
    lp = lp * 0.92 + rng() * 0.08;
    const sig = Math.tanh((Math.sin(phase) * 0.88 + punch * 0.55 + lp * Math.exp(-t * 8) * 0.35) * env * 1.1);
    L[i] = sig;
    R[i] = sig * 0.98;
  }
  writeWavStereo(outPath, L, R);
}

/**
 * SFX: Switch Click metalico (palanca / interruptor de la consola de Milgram).
 */
export function generateSwitchClick(outPath, count = 1, spacingSec = 0.14) {
  const dur = Math.max(0.35, count * spacingSec + 0.25);
  const n = Math.ceil(dur * SR);
  const L = new Float32Array(n);
  const R = new Float32Array(n);
  const rng = makeRng(15);

  for (let c = 0; c < count; c++) {
    const startIdx = Math.floor(c * spacingSec * SR);
    const pitchShift = 1.0 + c * 0.08;
    for (let j = 0; j < Math.floor(0.12 * SR); j++) {
      const idx = startIdx + j;
      if (idx >= n) break;
      const t = j / SR;
      const click1 = Math.exp(-t * 140) * (rng() * 0.65 + Math.sin(2 * Math.PI * 1950 * pitchShift * t) * 0.5);
      const body = Math.exp(-t * 55) * Math.sin(2 * Math.PI * 420 * pitchShift * t) * 0.55;
      const snap2 = t > 0.018 ? Math.exp(-(t - 0.018) * 180) * Math.sin(2 * Math.PI * 3100 * pitchShift * (t - 0.018)) * 0.45 : 0;
      const s = Math.tanh((click1 + body + snap2) * 1.15);
      L[idx] += s * 0.85;
      R[idx] += s * 0.85;
    }
  }
  writeWavStereo(outPath, L, R);
}

/**
 * SFX: Heartbeat (doble latido tenso lub-dub).
 */
export function generateHeartbeat(outPath) {
  const dur = 1.05;
  const n = Math.ceil(dur * SR);
  const L = new Float32Array(n);
  const R = new Float32Array(n);

  function addThump(offsetSec, amp, fStart) {
    const startIdx = Math.floor(offsetSec * SR);
    let ph = 0;
    for (let j = 0; j < Math.floor(0.32 * SR); j++) {
      const idx = startIdx + j;
      if (idx >= n) break;
      const t = j / SR;
      const f = fStart * Math.exp(-t * 9.0) + 34;
      ph += (2 * Math.PI * f) / SR;
      const env = Math.min(1, t / 0.012) * Math.exp(-t * 13.5);
      const val = Math.sin(ph) * env * amp;
      L[idx] += val;
      R[idx] += val;
    }
  }
  addThump(0.02, 0.92, 85);
  addThump(0.24, 0.68, 72);
  writeWavStereo(outPath, L, R);
}

/**
 * SFX: Whoosh Dark (transicion cinematica oscura).
 */
export function generateWhooshDark(outPath) {
  const dur = 0.65;
  const n = Math.ceil(dur * SR);
  const L = new Float32Array(n);
  const R = new Float32Array(n);
  const rng = makeRng(65);
  let lpL = 0;
  let lpR = 0;

  for (let i = 0; i < n; i++) {
    const t = i / SR;
    const env = Math.sin(Math.PI * (t / dur)) ** 1.6;
    const cutoff = 0.02 + 0.16 * env;
    lpL = lpL * (1 - cutoff) + rng() * cutoff;
    lpR = lpR * (1 - cutoff) + rng() * cutoff;
    const sweep = Math.sin(2 * Math.PI * (140 - 75 * (t / dur)) * t) * 0.28;
    L[i] = Math.tanh((lpL * 2.2 + sweep) * env);
    R[i] = Math.tanh((lpR * 2.2 + sweep) * env);
  }
  writeWavStereo(outPath, L, R);
}

/**
 * SFX: Electrical Hum + Zumbido de voltaje (60Hz + armonicos + chispa sutil).
 */
export function generateElectricalHum(outPath, dur = 1.4) {
  const n = Math.ceil(dur * SR);
  const L = new Float32Array(n);
  const R = new Float32Array(n);
  const rng = makeRng(4500);
  let hpPrev = 0;

  for (let i = 0; i < n; i++) {
    const t = i / SR;
    const env = Math.min(1, t / 0.08) * Math.min(1, (dur - t) / 0.25);
    const hum =
      0.38 * Math.sin(2 * Math.PI * 60 * t) +
      0.26 * Math.sin(2 * Math.PI * 120 * t) +
      0.16 * Math.sin(2 * Math.PI * 180 * t) +
      0.10 * Math.sin(2 * Math.PI * 300 * t);
    const rawN = rng();
    const buzz = (rawN - hpPrev) * 0.18 * (0.5 + 0.5 * Math.sin(2 * Math.PI * 60 * t));
    hpPrev = rawN;
    const s = Math.tanh((hum + buzz) * env * 0.72);
    L[i] = s;
    R[i] = s * 0.96;
  }
  writeWavStereo(outPath, L, R);
}

/**
 * SFX: Ding Clinical (tono limpio de laboratorio/expediente para revelar datos).
 */
export function generateDingClinical(outPath) {
  const dur = 1.1;
  const n = Math.ceil(dur * SR);
  const L = new Float32Array(n);
  const R = new Float32Array(n);

  for (let i = 0; i < n; i++) {
    const t = i / SR;
    const env = Math.min(1, t / 0.005) * Math.exp(-t * 4.2);
    const s1 = Math.sin(2 * Math.PI * 880 * t) * 0.45;
    const s2 = Math.sin(2 * Math.PI * 1318.5 * t) * 0.22 * Math.exp(-t * 2.0);
    const s3 = Math.sin(2 * Math.PI * 1760 * t) * 0.10 * Math.exp(-t * 5.0);
    const val = (s1 + s2 + s3) * env * 0.65;
    L[i] = val;
    R[i] = val;
  }
  writeWavStereo(outPath, L, R);
}
