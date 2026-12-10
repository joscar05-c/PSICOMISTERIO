/**
 * tts_engine.mjs — Motor de sintesis Edge TTS + WordBoundary para PsicoMisterio.
 * Ejecuta edge_tts (con token Sec-MS-GEC actualizado) recibiendo audio+timestamps en memoria
 * via stdout JSON, y Node.js escribe los archivos directamente en el disco real.
 */

import { execFileSync } from "node:child_process";
import fs from "node:fs";
import path from "node:path";

const PY_SNIPPET = `
import asyncio, base64, json, sys, edge_tts

async def run():
    payload = json.loads(sys.stdin.read())
    comm = edge_tts.Communicate(
        payload["text"],
        voice=payload["voice"],
        rate=payload.get("rate", "+6%"),
        pitch=payload.get("pitch", "-2Hz"),
        boundary="WordBoundary",
    )
    audio = bytearray()
    words = []
    async for chunk in comm.stream():
        if chunk["type"] == "audio":
            audio.extend(chunk["data"])
        elif chunk["type"] == "WordBoundary":
            words.append({
                "text": chunk["text"],
                "start": round(chunk["offset"] / 10_000_000, 3),
                "dur": round(chunk["duration"] / 10_000_000, 3),
            })
    out = {
        "audio_b64": base64.b64encode(bytes(audio)).decode("ascii"),
        "words": words,
    }
    sys.stdout.write(json.dumps(out, ensure_ascii=False))

asyncio.run(run())
`;

export function synthesizeToDisk({ text, voice, rate = "+6%", pitch = "-2Hz", outMp3Path }) {
  fs.mkdirSync(path.dirname(outMp3Path), { recursive: true });
  const raw = execFileSync("python", ["-c", PY_SNIPPET], {
    input: JSON.stringify({ text, voice, rate, pitch }),
    encoding: "utf8",
    maxBuffer: 50 * 1024 * 1024,
  });
  const parsed = JSON.parse(raw);
  const buf = Buffer.from(parsed.audio_b64, "base64");
  fs.writeFileSync(outMp3Path, buf);
  return {
    outMp3Path,
    bytes: buf.length,
    words: parsed.words,
  };
}
