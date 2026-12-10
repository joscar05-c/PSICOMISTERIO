# PsicoMisterio — Producción 3D (Blender 3.6 LTS + Remotion)

Proyecto **100% independiente** de `Historia en Palitos`. Todas las salidas viven exclusivamente en `out/`.

## Estructura de Carpetas
- `blender/core/` — Motor 3D reutilizable (`psico_engine.py`: personajes 3D minimalistas, iluminación Noir Psicológico, cámaras).
- `blender/escenas/` — Scripts `bpy` de cada documental, Short 3D y placa HD.
- `scripts/audio/` — Generación de locución cinematográfica (`edge-tts` + `WordBoundary`), SFX y BGM 0% copyright.
- `src/` — Composiciones Remotion (subtítulos exactos, branding, placas 4:5 de Facebook y montaje final).
- `tools/blender-3.6.23-windows-x64/` — Blender 3.6 LTS portable (EEVEE clásico optimizado para GT 740M / CPU).
- `out/` — **EXCLUSIVO PsicoMisterio**:
  - `out/canal/` — Plan anual 2026–2027 (`.md` + `.csv`), guía YouTube + Facebook, reglas 3D y branding oficial.
  - `out/largos/` — Videos largos 16:9 + miniaturas + `descripcion_youtube.txt`.
  - `out/shorts/` — Shorts / Reels 9:16 + portadas + `descripcion_redes.txt`.
  - `out/facebook/` — Placas 4:5 (`1080×1350`) y carruseles para monetización en Facebook.
  - `out/voice-tests/` — Muestras de voz candidatas para elegir la voz oficial del canal.

## Comandos Útiles
- Previsualizar en Remotion Studio: `npm run dev`
- Re-renderizar branding oficial (avatar, banner YT, portada FB, marca de agua): `npm run render:branding`
- Verificar TypeScript / ESLint: `npm run lint`
