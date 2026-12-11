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

## 2026-12-10 — Regla Crítica de Sistema: Scripts de Disco en Node.js (`.mjs`) en lugar de `python.exe`
- **Hallazgo real:** En esta PC Windows, cualquier proceso ejecutado como `python.exe` escribe dentro de un sistema de archivos virtualizado (los archivos solo son visibles para `python.exe` y NO aparecen en el Explorador de Windows, PowerShell ni Node). En cambio, **`node.exe`** y **`blender.exe`** escriben 100% directo al disco real.
- **Solución permanente para PsicoMisterio:** Todos los scripts de generación de voces (`msedge-tts` con `WordBoundary`), manifiestos, SFX/BGM y planes anuales (`.md`/`.csv`) se ejecutan en **Node.js (`.mjs`)**, mientras que todo el 3D se ejecuta directamente con **`blender.exe`** (que sí escribe al disco real).

## 2026-12-10 — Voz Oficial Seleccionada por el Usuario
- **Voz oficial de PsicoMisterio:** `es-ES-AlvaroNeural` (`03_alvaro_es_misterio`, `rate="+6%"`, `pitch="-2Hz"`, `boundary="WordBoundary"` vía `scripts/audio/tts_engine.mjs`).
- **Siguiente entregable inmediato:** Producir el **Short 3D `S-001` (Milgram: 40 psiquiatras vs. 65% descarga máxima)** en Blender 3.6 LTS + Remotion para impulsar el video largo `L-01` ya publicado.

## 2026-12-10 — Producción Completa de Short 3D `S-001` (Milgram 1% vs 65%) y Hallazgos Clave
- **Hallazgo crítico adicional de disco (`ffmpeg.exe` de WinGet):** Igual que `python.exe`, `ffmpeg.exe` instalado vía WinGet (`Microsoft.Winget.Source_8wekyb3d8bbwe`) virtualiza archivos escritos directamente a disco. **Solución permanente:** invocar siempre `ffmpeg` escribiendo a **`pipe:1`** (`-f wav pipe:1` o `-f image2pipe -vcodec png pipe:1`) desde `node.exe` y guardar el buffer en disco real con `fs.writeFileSync(...)`. Aplicado en `scripts/audio/generar_s001_audio.mjs` y `scripts/qa/generar_tira_qa.mjs`.
- **Producción 3D `S-001` (`blender/escenas/render_s001_milgram.py`):** 14 planos 3D completamente distintos en 3 escenarios Noir (Laboratorio Yale con vidrio transparente hacia la sala contigua del Alumno y cable rojo desconectado sobre la mesa, Gráfica 3D `1% vs 65%`, Estado Agéntico 3D con anillos neuronales, Multitud 3D de 20 figuras con 13/20 = 65% en rojo, y Corredor Moderno) + portada HD `1080×1920` (24 samples).
- **Audio 0% copyright 100% Node.js (`scripts/audio/sound_designer.mjs`):** Sintetizador procedural propio de BGM Dark Ambient Noir (al 12%) y 7 SFX (`sub_boom`, `switch_click`, `switch_cascade`, `heartbeat`, `whoosh_dark`, `electrical_hum`, `ding_clinical`) sin dependencias externas ni riesgo de Content ID.
- **QA Visual salvavidas:** La revisión obligatoria de la tira de los 14 fotogramas detectó y permitió corregir de inmediato: (a) 2 cámaras macro (`01` y `10`) que coincidían con el volumen de `Autoridad` en `(0.82, 0.05)`, reubicadas al cuadrante frontal-izquierdo despejado, (b) el encuadre de la portada `9:16` abierto a `35mm` para mostrar completos a Sujeto y Autoridad, y (c) el espaciado entre palabras en `WordByWordCaptions.tsx` (`columnGap: 22`, `fontSize: 60`).
- **Entregables finales en `out/shorts/s001_milgram_65/`:** `S001_Milgram_65_1080x1920.mp4` (`48.85 s`, `1080×1920 @ 30fps`), `portada_9x16.png`, `descripcion_redes.txt` (6 secciones obligatorias) y `qa/tira_fotogramas_s001.png`.
- **Siguiente entregable del Plan V2:** Short 3D `S-002` (*"Las 4 frases exactas con las que un desconocido te hace obedecer sin amenazas"*) + Carrusel 4:5 `FB-002` para seguir impulsando `L-01`.

## 2026-12-10 — Producción Completa de Short 3D `S-002` (Las 4 Frases de Milgram) con Bucle Infinito Real (`14 → 01`)
- **Arquitectura de Bucle Viral Perfecto (Audio + 3D + Música):**
  1. **Costura de voz sin caída tonal (`WordBoundary`):** En `scripts/audio/generar_s002_audio.mjs`, el plano final (`14_cierre_loop_close`) se sintetiza pasando una cláusula continua (`"...por si crees que a ti nunca te dominarían las cuatro frases exactas."`) y recortando justo tras `"dominarían"` con `WordBoundary` + micro-fade de 12 ms y `pauseAfter: 0.02 s`. Así `es-ES-AlvaroNeural` mantiene entonación ascendente/continua y enlaza en un solo respiro con el segundo `0.0` (`"Las cuatro frases exactas con las que un desconocido te hace obedecer sin amenazas."`).
  2. **Costura visual 3D píxel a píxel (`render_s002_frases.py`):** El plano `14_cierre_loop_close` aterriza su cámara, objetivo, lente (`44mm`), iluminación y pose exactamente en `LOOP_CAM_LOC / LOOP_CAM_TGT` (los mismos valores exactos del frame 1 de `01_hook_loop_open`), y en Remotion (`ShortS002Frases.tsx`) ambos extremos fijan `scale = 1.000` sin flash de corte en frame 0. Verificado visualmente lado a lado en `qa/verificacion_bucle_14_vs_01.png`.
  3. **BGM circular sin silencio final (`sound_designer.mjs`):** Nuevo parámetro `{ seamlessLoop: true }` en `generateDarkAmbientBgm` que sintetiza `1.5 s` adicionales y aplica crossfade circular (`sin/cos`) sobre el arranque para que la música dark ambient reinicie sin saltos ni caídas.
- **14 planos distintos aprobados al primer intento en Blender 3.6 LTS:** Laboratorio Yale + carpeta de protocolo de 4 frases + **puerta de salida abierta con luz cálida de pasillo**, escalera 3D de 4 monolitos, monolito institucional con transferencia de responsabilidad, anfiteatro circular 65% (13 rojos vs 7 cian) y sala de juntas moderna con persianas ámbar.
- **Entregables finales en `out/shorts/s002_frases_obediencia/`:** `S002_Frases_Obediencia_1080x1920.mp4` (`49.87 s`, `1080×1920 @ 30fps`), `portada_9x16.png`, `descripcion_redes.txt` (6 secciones obligatorias), `qa/tira_fotogramas_s002.png` y `qa/verificacion_bucle_14_vs_01.png`.
- **Siguiente entregable del Plan V2:** Carrusel 4:5 `FB-002` (*"Los 4 mecanismos psicológicos de Milgram que hoy moldean tu obediencia en el trabajo"*) o Short 3D `S-003` (*"Estado Agéntico: el interruptor de piloto automático que apaga tu culpa"*).

## 2026-12-11 — Producción Completa de Carrusel Facebook 4:5 `FB-002` (5 Láminas Hiperrealistas Noir)
- **Preferencia confirmada del usuario para carruseles/placas de Facebook:** Imágenes **hiperrealistas cinematográficas** (estética thriller psicológico 35mm tipo *David Fincher / Severance*, paleta Noir Psicológico azul petróleo + ámbar + cian + rojo alerta, generadas sin texto incrustado y maquetadas en Remotion para tipografía nítida en español).
- **Plantilla reutilizable creada:** `src/facebook/FacebookCarouselSlide.tsx` (`1080×1350`, badge superior, contador `01/05..05/05`, bloque de ejemplo laboral `"EN TU TRABAJO HOY"`, barra deslizable con indicadores de progreso y caja roja de debate final).
- **Entregables finales en `out/facebook/FB002_Milgram_Trabajo/`:** `FB002_01_Portada.png` .. `FB002_05_DistanciaMoral.png` (5/5 aprobadas por QA visual) + `FB002_post_facebook.txt` (copy sin enlace externo + 1er comentario fijado con enlace a `L-01`).
- **Siguiente entregable del Plan V2:** Short 3D `S-003` (*"Estado Agéntico: el interruptor de piloto automático que apaga tu culpa"*, con bucle infinito `14 → 01`) para seguir impulsando `L-01`.

## 2026-12-11 — Producción Completa de Short 3D `S-003` (Estado Agéntico) en Bucle Infinito (`14 → 01`)
- **Tiempo récord de render 3D (`23.45 min` para 14 planos + portada HD):** Al combinar sets conceptuales ligeros (`0.59–1.27 s/f`) con el laboratorio Yale (`1.26–2.39 s/f`), los 14 planos quedaron aprobados al primer intento sin re-renders.
- **Bucle infinito real (`14 → 01`):**
  - **Voz (`generar_s003_audio.mjs`):** cierre en `"encender en tu cabeza"` (recortado con `WordBoundary` desde cláusula continua, `pauseAfter: 0.02 s`) enlazando sin caída tonal con el segundo `0.0`: `"El interruptor de piloto automático que apaga tu culpa en segundos."` (`48.75 s` totales).
  - **Cámara 3D (`render_s003_agentico.py`):** ancla exacta `LOOP_CAM_LOC / LOOP_RINGS_ROT / LOOP_LEVER_X` en la Cámara Neuronal (busto escultórico + 3 anillos neuronales + palanca metálica 3D).
  - **BGM circular (`seamlessLoop: true`):** pista Dark Ambient al 12% (0% copyright) + 6 SFX procedurales.
- **Entregables finales en `out/shorts/s003_estado_agentico/`:** `S003_Estado_Agentico_1080x1920.mp4` (`48.75 s`, `1080×1920 @ 30fps`), `portada_9x16.png`, `descripcion_redes.txt` (6 secciones), `qa/tira_fotogramas_s003.png` y `qa/verificacion_bucle_14_vs_01.png`.
- **Siguiente entregable del Plan V2:** Short 3D `S-004` (*"La trampa del compromiso escalonado: por qué nadie empieza en 450 voltios"*) + Placa 4:5 realista `FB-003` para completar el impulso de `L-01`.
