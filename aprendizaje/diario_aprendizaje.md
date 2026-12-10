# Diario de Aprendizaje — PsicoMisterio

## 2026-12-10 — Creación del Proyecto Independiente y Arquitectura Blender 3.6 + Remotion
- **Separación total de rutas:** Proyecto independiente en `C:\laragon\www\PSICOMISTERIO\` completamente separado de `Historia en Palitos` (`C:\laragon\www\AI-VIDEOS\`). La carpeta `out/` es 100% exclusiva de `PsicoMisterio` (`out/canal/`, `out/largos/`, `out/shorts/`, `out/facebook/`, `out/voice-tests/`).
- **Hardware del equipo:** Intel Core `i7-4700MQ` + `NVIDIA GeForce GT 740M (2 GB VRAM)` + `Intel HD Graphics 4600`, Python `3.13.0`, Node `v24.21.0`, FFmpeg `9.1`.
- **Decisión de Blender:** Se eligió **Blender 3.6 LTS** (EEVEE clásico) por máxima compatibilidad y velocidad en GPUs NVIDIA Kepler (`GT 740M`) frente a EEVEE Next de Blender 4.2+.
- **Identidad y Estrategia heredada + mejorada:**
  - Estrategia V2 **Video Largo PRIMERO → Shorts DESPUÉS** con *Video relacionado* activo desde el segundo 1.
  - Arranque inmediato impulsando el **L-01 (Experimento de Milgram, Yale 1961)** ya publicado con 5 Shorts dedicados + placas/carruseles 4:5 para Facebook, seguido por **L-02 (Experimento de Asch, 1951)** ya prometido en el cierre de L-01.
  - Rotación sobre **7 pilares temáticos** (Experimentos, Psicología Oscura/Persuasión, Sesgos Cognitivos, Relaciones/Apego, Sueños/Memoria/Neurología, Dinero/Dopamina/Hábitos, Casos Reales/Histeria Colectiva).
  - Estilo visual: **personajes 3D minimalistas estilizados** en mundos 3D noir psicológico de Blender.
  - Regla permanente de metadatos de **6 secciones completas** en todos los videos.

## 2026-12-10 — Benchmark Real Blender 3.6.23 LTS (EEVEE) en GT 740M + i7-4700MQ
- **Modo Pesado (1080×1920 @ 30fps, 16 samples, SSR ON, sombras 1024):** `232.06 s` por 30 frames (**`7.735 s/frame`**) — inviable para Shorts diarios (~2.5 h por Short).
- **Modo Producción Fast EEVEE (720×1280 @ 24fps, 8 samples, SSR OFF, sombras 512, GTAO + Bloom + Filmic):** `34.92 s` por 24 frames (**`1.455 s/frame` — 5.3× más rápido**) manteniendo el look cinematográfico Noir Psicológico; Remotion escala limpio a `1080×1920` añadiendo subtítulos vectoriales nítidos y HUD.
- **Renders HD para Facebook 4:5 (`1080×1350`, 24 samples):** solo **`7.54 s`** por placa 3D.
- **QA Visual aplicado desde el día 1:** Se corrigió la cámara del retrato hero 3D (vista 3/4 frontal con gafas cian), se unificó la bata blanca en cono continuo sin escalón, y se calibró la altura de brazos en `seated_console` para que la mano flote sobre el interruptor rojo 450V sin atravesar la consola.
