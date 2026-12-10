# -*- coding: utf-8 -*-
"""
Genera 4 muestras de voz cinematografica para PsicoMisterio usando edge-tts
con verificacion de WordBoundary timestamps para subtitulos exactos.
Salida: C:\laragon\www\PSICOMISTERIO\out\voice-tests\
"""

import asyncio
import json
import os
import edge_tts

OUT_DIR = r"C:\laragon\www\PSICOMISTERIO\out\voice-tests"
os.makedirs(OUT_DIR, exist_ok=True)

SAMPLE_TEXT = (
    "Cuarenta psiquiatras juraron que menos del uno por ciento llegaría hasta el final. "
    "En realidad, el sesenta y cinco por ciento presionó la descarga máxima, "
    "solo porque un desconocido con bata blanca se lo pidió."
)

CANDIDATES = [
    ("01_jorge_mx_grave", "es-MX-JorgeNeural", "+6%", "-3Hz"),
    ("02_gonzalo_co_documental", "es-CO-GonzaloNeural", "+7%", "-2Hz"),
    ("03_alvaro_es_misterio", "es-ES-AlvaroNeural", "+6%", "-2Hz"),
    ("04_tomas_ar_intenso", "es-AR-TomasNeural", "+6%", "-2Hz"),
]


async def synth(label, voice, rate, pitch):
    mp3_path = os.path.join(OUT_DIR, f"{label}.mp3")
    comm = edge_tts.Communicate(SAMPLE_TEXT, voice=voice, rate=rate, pitch=pitch, boundary="WordBoundary")
    words = []
    with open(mp3_path, "wb") as f:
        async for chunk in comm.stream():
            if chunk["type"] == "audio":
                f.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                words.append({
                    "text": chunk["text"],
                    "start": round(chunk["offset"] / 10_000_000, 3),
                    "dur": round(chunk["duration"] / 10_000_000, 3),
                })
    print(f"OK {label} ({voice}) -> {len(words)} WordBoundary tokens -> {mp3_path}")
    return {"label": label, "voice": voice, "rate": rate, "pitch": pitch, "word_count": len(words), "sample_words": words[:5]}


async def main():
    results = []
    for label, voice, rate, pitch in CANDIDATES:
        try:
            r = await synth(label, voice, rate, pitch)
            results.append(r)
        except Exception as e:
            print(f"WARN {label}: {e}")
    with open(os.path.join(OUT_DIR, "voice_candidates_manifest.json"), "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    asyncio.run(main())
