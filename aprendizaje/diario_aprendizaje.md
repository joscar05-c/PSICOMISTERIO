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

## 2026-12-11 — Producción Completa de Short 3D `S-004` (Compromiso Escalonado 15V → 450V) en Bucle Infinito (`14 → 01`)
- **Tiempo de render 3D (`23.41 min` para 14 planos + portada HD, con 1 ajuste rápido de 65 s en plano 11):** 5 sets Noir originales (Escalera Monumental de Voltaje `15V → 450V` con gradiente cian→ámbar→rojo, Laboratorio Yale 1961 con palanca inicial 15V y gesto de rechazo, Bóveda *"Pie en la Puerta"* con cuña ámbar, Cadena de 12 Dominós Monolíticos Crecientes y Trampa de 4 Muros Concéntricos con salida en 15V).
- **Bucle infinito real (`14 → 01`):**
  - **Voz (`generar_s004_audio.mjs`):** cierre en `"antes del primer paso"` (recortado con `WordBoundary` sin caída tonal, `pauseAfter: 0.02 s`) enlazando directo al segundo `0.0`: `"Por qué nadie empieza en cuatrocientos cincuenta voltios cuando quiere manipularte."` (`50.22 s` totales).
  - **Cámara 3D (`render_s004_escalonado.py`):** ancla exacta `LOOP_CAM_LOC / LOOP_CAM_TGT / LOOP_LENS` al pie de la Escalera de Voltaje `15V → 450V`.
  - **BGM circular (`seamlessLoop: true`):** pista Dark Ambient al 12% (0% copyright) + 7 SFX procedurales.
- **Entregables finales en `out/shorts/s004_compromiso_escalonado/`:** `S004_Compromiso_Escalonado_1080x1920.mp4` (`50.22 s`, `1080×1920 @ 30fps`), `portada_9x16.png`, `descripcion_redes.txt` (6 secciones), `qa/tira_fotogramas_s004.png` y `qa/verificacion_bucle_14_vs_01.png`.
- **Siguiente entregable del Plan V2:** Placa 4:5 hiperrealista `FB-003` (*"40 psiquiatras juraron que menos del 1% llegaría al final. Fallaron por 64 puntos porcentuales"*) y Short 3D `S-005` (*"El truco de la bata blanca que duplicó la obediencia"*) para cerrar el Bloque 1 (`L-01`).

## 2026-12-11 — Producción Completa de Placa Facebook 4:5 `FB-003` (Dato Shock Hiperrealista Yale 1961)
- **Nueva plantilla reutilizable creada:** `src/facebook/FacebookShockCard.tsx` (`1080×1350`, comparativa superior de 2 cajas `<1% VS 65%`, fotografía cinematográfica hiperrealista 35mm sin texto incrustado, titular editorial y caja roja de debate).
- **Entregables finales en `out/facebook/FB003_Milgram_40Psiquiatras/`:** `FB003_Milgram_40Psiquiatras_4x5.png` (aprobada 10/10 al primer intento en QA visual) + `FB003_post_facebook.txt` (copy sin enlace externo + 1er comentario fijado con enlace a `L-01`).
- **Siguiente entregable del Plan V2:** Short 3D `S-005` (*"El truco de la bata blanca que duplicó la obediencia (y sigue activo hoy)"*, en bucle infinito `14 → 01`) para completar al 100% todo el **Bloque 1 de Milgram (`L-01`)**.

## 2026-12-11 — Producción Completa de Short 3D `S-005` (El Truco de la Bata Blanca) en Bucle Infinito (`14 → 01`) — ¡BLOQUE 1 MILGRAM 100% COMPLETO!
- **Tiempo de render 3D (`22.51 min` para 14 planos + portada HD, más `2.53 min` de re-encuadre selectivo en planos `04`, `06` y `12` detectado en Pre-QA):** 5 sets Noir originales (Galería del Pedestal de la Bata Blanca con aro holográfico, Laboratorio Yale 1961 Variación #13, Comparativa Vestuario Bata vs Ropa Común con divisor luminoso y orbe dorado `"el mensaje"`, Gráfica 3D de Desplome `65% → 20%`, y Galería de Símbolos Modernos con aro de luz).
- **Regla matemática 9:16 confirmada en Pre-QA:** En formato vertical `720×1280` (`sensor_fit="AUTO"`), el ancho horizontal del sensor es solo `20.25 mm`, por lo que escenas de doble personaje separados `±1.05 m` requieren distancia `Y ≈ -4.8..-5.4 m` con lente `30–32 mm` para dar aire limpio a ambos lados.
- **Bucle infinito real (`14 → 01`):**
  - **Voz (`generar_s005_audio.mjs`):** cierre en `"detectes al instante"` (recortado con `WordBoundary` sin caída tonal, `pauseAfter: 0.02 s`) enlazando directo al segundo `0.0`: `"El truco de la bata blanca que triplicó la obediencia en Yale."` (`49.36 s` totales, `1481 frames @ 30fps`, `155` palabras).
  - **Cámara 3D (`render_s005_bata_blanca.py`):** ancla exacta `LOOP_CAM_LOC = (-1.12, -2.18, 1.38)` en la Galería del Pedestal de la Bata Blanca (`verificacion_bucle_14_vs_01.png` verificada al píxel).
  - **BGM circular (`seamlessLoop: true`):** pista Dark Ambient al 12% (0% copyright) + 6 SFX procedurales.
- **Entregables finales en `out/shorts/s005_bata_blanca/`:** `S005_Bata_Blanca_1080x1920.mp4` (`49.39 s`, `29.6 MB`, `1080×1920 @ 30fps`), `portada_9x16.png`, `descripcion_redes.txt` (6 secciones obligatorias), `qa/tira_fotogramas_s005.png`, `qa/qa_strip_act1_shots_01_07.png`, `qa/qa_strip_act2_3_shots_08_14.png` y `qa/verificacion_bucle_14_vs_01.png`.
- **Hito cumplido:** **Bloque 1 completo al 100%** (`L-01` publicado + `S-001`, `S-002`, `S-003`, `S-004`, `S-005` + `FB-001`, `FB-002`, `FB-003`).
- **Siguiente bloque del Plan V2:** **Bloque 2 — Video Largo `L-02`** (*"Expediente #02: El Experimento de Asch, 1951 — Por Qué el 75% Miente Para No Quedarse Solo"*), seguido de sus Shorts `S-006..S-010` y piezas Facebook `FB-004..FB-006`.

## 2026-12-14 — Producción Completa del Video Largo Documental 3D `L-02` (Expediente #02: El Experimento de Asch, 1951) — ¡VIDEO ANCLA DEL BLOQUE 2 LISTO!
- **Formato y Estilo Confirmado para Videos Largos 16:9:**
  - **100% clips 3D animados en Blender 3.6 LTS** (`96` planos animados, `7` mundos Noir Psicológico distintos, `1280×720 @ 24fps` escalados con nitidez a `1920×1080 @ 30fps` en Remotion, `15:01` totales, `2,606` palabras con `es-ES-AlvaroNeural`).
  - **Documental limpio 16:9 sin subtítulos quemados** + archivo `subtitulos_es.srt` (`1,692` líneas) generado desde `WordBoundary` exacto para subir directo a YouTube Studio (CC opcionales), complementado con cintas de capítulo animadas, tarjetas interactivas de Asch (`X` vs `A/B/C`), cifras clave y citas editoriales.
- **Aprendizajes técnicos críticos aplicados:**
  1. **Pipeline 3D 100% reanudable por escenario y clip (`--stages`, `--shots`, `--preview-stages`, salto automático de `.mp4 > 10 KB` + auditoría `ffprobe`):** Permitió sobrevivir reinicios del equipo sin perder un solo clip renderizado y validar los 7 escenarios en 39 segundos antes de lanzar horas de GPU.
  2. **Aceleración Fast EEVEE 16:9 (`6 samples`, `use_soft_shadows = False`, `shadow_cube_size = 512`, `SSR = False`):** Redujo el tiempo de render ~40% (`0.66–0.88 s/f`) manteniendo Bloom, GTAO y look Filmic impecables.
  3. **Regla de pivotes en `psico_engine.add_box`:** `add_box` aplica `size` en `obj.scale`; si se anima escala en un eje (ej. láser de calibración), siempre montar el mesh bajo un `Empty` pivote para no deformar grosor en Y/Z.
  4. **Regla de altura de cabeza en personajes sentados (`pose="seated"`):** La cabeza se ubica en `Z ≈ 1.44–1.50 m` (no `1.22 m`); detectado y corregido selectivamente en Pre-QA sobre los 7 primeros planos de la Silla #7.
  5. **FFmpeg 9.1 rejillas QA:** Usar `hstack` + `vstack` encadenados en lugar de `xstack` con expresiones `w0*2` para evitar solapamientos.
- **Entregables finales en `out/largos/l02_experimento_asch/`:**
  - `L02_Experimento_Asch_1920x1080.mp4` (`15:01`, `556.5 MB`, `1920×1080 @ 30fps`, `H.264 CRF 18`, `AAC 48 kHz estéreo`, 0% copyright).
  - `miniatura_youtube_1280x720.png` (Miniatura 16:9 de alto CTR aprobada en QA).
  - `subtitulos_es.srt` (subtítulos sincronizados al milisegundo para YouTube Studio).
  - `descripcion_youtube.txt` (6 secciones obligatorias + 7 capítulos automáticos exactos + puente a `L-01` Milgram y teaser a `L-03`).
  - `qa/qa_l02_bloque1_prologo_cap1.png`, `qa/qa_l02_bloque2_cap2_cap4.png`, `qa/qa_l02_bloque3_cap4_cap6.png`, `qa/tira_fotogramas_l02.png`.
- **Siguiente paso del Plan V2:** Publicar `L-02` en YouTube (ancla del Bloque 2) y producir sus satélites conectados al Video Relacionado: **Short 3D `S-006`** (*"Cómo 7 actores hicieron que gente inteligente negara la longitud obvia de una línea"*), **Placa 4:5 realista `FB-004`** (*Test Visual de Asch*) y `S-007..S-010` + `FB-005`.

## 2026-12-14 — Producción Completa de Short 3D `S-006` (7 Actores vs 1 Persona — Asch 1951) en Bucle Infinito (`14 → 01`)
- **Tiempo récord de render 3D (`14.57 min` para los 14 planos + portada HD, más `58 s` de ajuste de cámara en Plano 13):** Aplicando el preset Fast EEVEE optimizado (`720×1280 @ 24fps`, `6 samples`, `use_soft_shadows = False`, `SSR = False`) sobre 4 sets Noir 9:16 (Galería Monumental de Líneas con pivote láser, Sala Semicircular Swarthmore 1951, Gráfica 3D `75% / 36.8%` + Escáner Cerebral fMRI y Círculo de Unanimidad Moderno).
- **Bucle infinito real (`14 → 01`):**
  - **Voz (`generar_s006_audio.mjs`):** cierre sin caída tonal en *«...y así descubres en segundos»* (`pauseAfter: 0.02 s`) enlazando en un solo respiro con el segundo `0.0`: *«Cómo siete actores hicieron que gente inteligente negara una línea obvia.»* (`53.67 s`, `1,610` frames @ 30fps, `165` palabras).
  - **Cámara 3D (`render_s006_asch_7actores.py`):** ancla exacta `LOOP_CAM_LOC = (-0.55, -5.55, 1.58)` (`verificacion_bucle_14_vs_01.png` verificada al píxel).
  - **BGM circular (`seamlessLoop: true`):** pista Dark Ambient al 12% (0% copyright) + 6 SFX procedurales.
- **Entregables finales en `out/shorts/s006_asch_7actores/`:** `S006_Asch_7Actores_1080x1920.mp4` (`53.68 s`, `35.8 MB`, `1080×1920 @ 30fps`), `portada_9x16.png`, `descripcion_redes.txt` (6 secciones empujando a `L-02`), `qa/tira_fotogramas_s006.png`, `qa/qa_strip_act1_shots_01_07.png`, `qa/qa_strip_act2_3_shots_08_14.png` y `qa/verificacion_bucle_14_vs_01.png`.
- **Siguiente entregable del Plan V2:** Placa Facebook 4:5 hiperrealista **`FB-004`** (*"Test de Asch: si 7 personas en una sala juran que la línea A mide igual que la C, ¿callarías o discutirías?"*) seguida del Short 3D **`S-007`** (*"El número mágico de personas que necesita un grupo para doblegar tu criterio"*).

## 2026-12-14 — Producción Completa de Placa Facebook 4:5 `FB-004` (Test Visual Hiperrealista Asch 1951) + Regla Permanente de Git
- **REGLA PERMANENTE CONFIRMADA POR EL USUARIO:** Al concluir **cada** pieza entregable (Video Largo, Short/Reel, Placa 4:5 o Carrusel), ejecutar automáticamente **`git add` + `git commit` + `git push origin main`** de todos los archivos ligeros (respetando `.gitignore`, sin videos/audios pesados) para mantener sincronizada la laptop del trabajo con la PC de casa.
- **Nueva plantilla reutilizable creada:** `src/facebook/FacebookVisualTestCard.tsx` (`1080×1350`, tarjeta visual interactiva `X` vs `A / B / C?` con badge de presión grupal en la banda superior, fotografía 35mm hiperrealista Noir al centro sin tapar rostros, titular editorial y caja roja de debate abajo).
- **Entregables finales en `out/facebook/FB004_Asch_TestVisual/`:** `FB004_Asch_TestVisual_4x5.png` (QA visual 10/10, margen superior de la línea `C?` afinado) + `FB004_post_facebook.txt` (copy sin enlace externo + 1er comentario fijado con enlace a `L-02`).
- **Siguiente entregable del Plan V2:** Short 3D **`S-007`** (*"El número mágico de personas que necesita un grupo para doblegar tu criterio"*, en bucle infinito `14 → 01` conectado a `L-02`).

## 2026-12-14 — Producción Completa de Short 3D `S-007` (El Número Mágico: 3 Personas — Asch 1951) en Bucle Infinito (`14 → 01`)
- **Nuevo récord de render 3D (`13.98 min` para los 14 planos + portada HD, más `55 s` de ajuste 3/4 en Plano 03):** 4 sets Noir 9:16 originales (Curva 3D de Meseta `1 → 2 → 3[halo] → 4 → 7 → 15`, Arena de Escala `1 vs 1 / 2 / 15`, Trío de Unanimidad con 3 pantallas sociales + anillo esmeralda de antídoto, y Escáner Cerebral fMRI).
- **Bucle infinito real (`14 → 01`):**
  - **Voz (`generar_s007_audio.mjs`):** cierre sin caída tonal en *«...y nunca olvidarás por qué»* (`pauseAfter: 0.02 s`) enlazando en un solo respiro con el segundo `0.0`: *«El número mágico de personas que rompe tu criterio no es diez.»* (`54.72 s`, `1,642` frames @ 30fps, `173` palabras).
  - **Cámara 3D (`render_s007_numero_magico.py`):** ancla exacta `LOOP_CAM_LOC = (-0.85, -5.85, 1.75)` (`verificacion_bucle_14_vs_01.png` verificada al píxel).
  - **BGM circular (`seamlessLoop: true`):** pista Dark Ambient al 12% (0% copyright) + 6 SFX procedurales.
- **Entregables finales en `out/shorts/s007_numero_magico/`:** `S007_Numero_Magico_1080x1920.mp4` (`54.74 s`, `37.7 MB`, `1080×1920 @ 30fps`), `portada_9x16.png`, `descripcion_redes.txt` (6 secciones empujando a `L-02`), `qa/tira_fotogramas_s007.png`, `qa/qa_strip_act1_shots_01_07.png`, `qa/qa_strip_act2_3_shots_08_14.png` y `qa/verificacion_bucle_14_vs_01.png`.
- **Siguiente entregable del Plan V2:** Short 3D **`S-008`** (*"Por qué UN solo aliado rompe casi por completo la presión social (Asch 1951)"*, en bucle infinito `14 → 01` conectado a `L-02`).

## 2026-12-14 — Producción Completa de Short 3D `S-008` (Un Solo Aliado Rompe la Presión Social — Asch 1951) en Bucle Infinito (`14 → 01`)
- **Lección técnica consolidada en Pre-QA (`Piv_AllyBeacon`):** En `psico_engine.add_box(..., size=(...))`, el tamaño se guarda en `obj.scale`. Al animar o reiniciar escala a `(1, 1, 1)` sobre un haz fino, la geometría se infla en un bloque gigante de `1 m`. Se corrigió emparentando `AllyBeacon` bajo un `Empty` pivote (`Piv_AllyBeacon`) y re-renderizando únicamente Set A (`01, 04, 12, 13, 14` + portada) con `--force`.
- **Render 3D en Blender 3.6 LTS (`14.88 min` para los 14 planos + portada HD):** 4 sets Noir 9:16 originales (Alianza Esmeralda con anillo y haz vertical + mayoría carmesí, Muro de 7 Actores con grieta de unanimidad y salida del aliado, Gráfica 3D comparativa `37% → 5.5% → 9%` sobre malla holográfica, y Sala del Disidente Dorado con las 3 barras de Asch).
- **Bucle infinito real (`14 → 01`):**
  - **Voz (`generar_s008_audio.mjs`):** cierre sin caída tonal en *«...para que entiendas hoy cómo»* (`pauseAfter: 0.02 s`) enlazando en un solo respiro con el segundo `0.0`: *«Un solo aliado rompe casi por completo la presión social.»* (`53.26 s`, `1,598` frames @ 30fps, `170` palabras).
  - **Cámara 3D (`render_s008_un_aliado.py`):** ancla exacta `LOOP_CAM_LOC = (-0.30, -5.20, 1.55)` (`verificacion_bucle_14_vs_01.png` verificada al píxel).
  - **BGM circular (`seamlessLoop: true`):** pista Dark Ambient al 12% (0% copyright) + 6 SFX procedurales.
- **Entregables finales en `out/shorts/s008_un_aliado/`:** `S008_Un_Aliado_1080x1920.mp4` (`53.27 s`, `37.3 MB`, `1080×1920 @ 30fps`), `portada_9x16.png`, `descripcion_redes.txt` (6 secciones empujando a `L-02`), `qa/tira_fotogramas_s008.png`, `qa/qa_strip_act1_shots_01_07.png`, `qa/qa_strip_act2_3_shots_08_14.png` y `qa/verificacion_bucle_14_vs_01.png`.
- **Siguiente entregable del Plan V2:** Carrusel Facebook 4:5 hiperrealista de 6 láminas **`FB-005`** (*"5 señales de que estás cediendo a la conformidad social sin darte cuenta"*, Domingo 3 ene 2027 · 18:00 UTC-5, link a `L-02` solo en 1er comentario).

## 2026-12-14 — Producción Completa de Carrusel Facebook 4:5 `FB-005` (5 Señales de Conformidad Social — 6 Láminas Hiperrealistas 35mm Noir)
- **Mejora retrocompatible en `src/facebook/FacebookCarouselSlide.tsx`:** Se añadieron el acento `"emerald"` (`#10B981`, firma visual del antídoto del primer aliado en Bloque 2) y la prop opcional `imageObjectPosition` (por defecto `"50% 50%"`, permitiendo alinear con precisión retratos 3:4 dentro del marco 4:5 sin recortar rostros ni invadir la banda tipográfica inferior).
- **Fotografía 35mm Noir hiperrealista (`public/renders/fb005/fb005_raw_01..06.jpg`):** 6 escenas de cine neo-noir generadas sin texto incrustado y con estética unificada (Portada en sala de juntas, Autocensura preventiva, Escaneo de reacciones ajenas, Asentimiento en silencio, Distorsión perceptiva frente al vidrio nocturno, y Primer Aliado rompiendo el silencio).
- **Entregables finales en `out/facebook/FB005_Conformidad_5Senales/`:** 6 láminas PNG `1080×1350` (`FB005_01_Portada.png` .. `FB005_06_Senal05_EsperarAliado.png`, QA visual 10/10 en las 6) + `FB005_post_facebook.txt` (copy sin enlace externo en el cuerpo + 1er comentario fijado empujando a `L-02`).
- **Siguiente entregable del Plan V2:** Short 3D **`S-009`** (*"Influencia normativa vs. informativa: ¿dudas de tus ojos o solo temes quedar mal?"*, Lunes 4 ene 2027 · 18:30 UTC-5, en bucle infinito `14 → 01` conectado a `L-02`).

## 2026-12-15 — Producción Completa de Short 3D `S-009` (Influencia Normativa vs. Informativa — Asch 1951) en Bucle Infinito (`14 → 01`)
- **Cero re-renders correctivos (Pre-QA 14/14 al primer intento):** La regla de pivotes `Empty` (`Piv_*`) para toda geometría animada de `add_box` y los encuadres verticales 9:16 compactos funcionaron sin un solo error en los 4 sets Noir (`18.04 min` en Blender 3.6 LTS para 14 planos animados + portada HD `1080×1920`): Arena Dual (Monolito Cyan Óptico `INFORMATIVA` vs Monolito Carmesí `NORMATIVA` + haz de claridad), Sala Informativa con fila social hacia arco cyan y anillos ópticos giratorios, Tribunal Normativo carmesí con alerta fMRI de amígdala, y Cabina de Voto Privado + Gráfica 3D de desplome `-66%`.
- **Bucle infinito real (`14 → 01`):**
  - **Voz (`generar_s009_audio.mjs`):** cierre sin caída tonal en *«...para que te preguntes»* (`keepWordCount: 9`, `pauseAfter: 0.02 s`) enlazando en un solo respiro con el segundo `0.0`: *«Cuando cedes ante un grupo, ¿dudas de tus ojos o solo temes quedar mal?»* (`54.59 s`, `1,638` frames @ 30fps, `169` palabras).
  - **Cámara 3D (`render_s009_normativa_informativa.py`):** ancla exacta `LOOP_CAM_LOC = (0.0, -4.85, 1.62)` (`verificacion_bucle_14_vs_01.png` verificada al píxel).
  - **BGM circular (`seamlessLoop: true`):** pista Dark Ambient al 12% (0% copyright) + 6 SFX procedurales.
- **Entregables finales en `out/shorts/s009_normativa_informativa/`:** `S009_Normativa_Informativa_1080x1920.mp4` (`54.61 s`, `42.0 MB`, `1080×1920 @ 30fps`), `portada_9x16.png`, `descripcion_redes.txt` (6 secciones empujando a `L-02`), `qa/tira_fotogramas_s009.png`, `qa/qa_strip_act1_shots_01_07.png`, `qa/qa_strip_act2_3_shots_08_14.png` y `qa/verificacion_bucle_14_vs_01.png`.
- **Siguiente entregable del Plan V2:** Short 3D **`S-010`** (*"El truco de 3 segundos para no caer en la presión de grupo en reuniones reales"*, Miércoles 6 ene 2027 · 18:30 UTC-5, en bucle infinito `14 → 01`, cierre del Bloque 2 `L-02`).

## 2026-12-15 — Producción Completa de Short 3D `S-010` (El Truco de 3 Segundos en Reuniones) en Bucle Infinito (`14 → 01`) — ¡BLOQUE 2 (`L-02`) 100% COMPLETADO!
- **Cierre completo del Bloque 2 (Experimento de Asch, 1951):** `L-02` + `S-006` + `FB-004` + `S-007` + `S-008` + `FB-005` + `S-009` + `S-010` (8/8 piezas producidas, verificadas visualmente y sincronizadas en `origin/main`).
- **Pre-QA y QA final 14/14 al primer intento (`25.06 min` en Blender 3.6 LTS):** 4 sets Noir 9:16 originales (Arena del Cronómetro de 3 Segundos con 3 pilares secuenciales + halo cyan + 2 aliados esmeralda, Mesa de Juntas Carmesí con carril de contagio en cadena, Estación de Anclaje Privado con bloc holográfico de 3 palabras y escudo cognitivo cyan, y Gráfica 3D `-66%` + Ondas calmas esmeralda-cyan «Otro Ángulo»).
- **Bucle infinito real (`14 → 01`):**
  - **Voz (`generar_s010_audio.mjs`):** cierre sin caída tonal en *«...para que recuerdes siempre cómo»* (`keepWordCount: 10`, `pauseAfter: 0.02 s`) enlazando en un solo respiro con el segundo `0.0`: *«Con este truco de tres segundos, la presión de grupo no te doblega en reuniones.»* (`57.11 s`, `1,713` frames @ 30fps, `180` palabras).
  - **Cámara 3D (`render_s010_truco_3seg.py`):** ancla exacta `LOOP_CAM_LOC = (0.0, -4.85, 1.60)` (`verificacion_bucle_14_vs_01.png` verificada al píxel).
  - **BGM circular (`seamlessLoop: true`):** pista Dark Ambient al 12% (0% copyright) + 6 SFX procedurales.
- **Entregables finales en `out/shorts/s010_truco_3seg/`:** `S010_Truco_3Seg_1080x1920.mp4` (`57.11 s`, `40.3 MB`, `1080×1920 @ 30fps`), `portada_9x16.png`, `descripcion_redes.txt` (6 secciones empujando a `L-02`), `qa/tira_fotogramas_s010.png`, `qa/qa_strip_act1_shots_01_07.png`, `qa/qa_strip_act2_3_shots_08_14.png` y `qa/verificacion_bucle_14_vs_01.png`.
- **Siguiente entregable del Plan V2 (arranque del Bloque 3):** Video Largo Ancla 16:9 **`L-03`** (*"Expediente #03: 7 Bugs Invisibles de tu Cerebro Que Te Hacen Tomar Malas Decisiones Todos los Días (11 min)"*, Sábado 9 ene 2027 · 11:30 UTC-5, 100% 3D animado en Blender + formato cine limpio + `subtitulos_es.srt`).

## 2026-12-16 — Producción Completa de Video Largo Ancla `L-03` ("7 bugs de tu cerebro que sabotean tus decisiones") + Nueva Regla Permanente de Alto CTR YouTube
- **NUEVA REGLA PERMANENTE DE PACKAGING / ALTO CTR EN YOUTUBE (confirmada por el usuario):**
  - **Títulos cortos (< 60 caracteres para que no se recorten en móvil):** eliminar prefijo `Expediente #XX:` al inicio, eliminar sufijos de duración como `(11 min)` y eliminar subtítulos triples tipo ensayo; poner el gancho/problema humano desde la primera palabra.
  - **Sinergia Título + Miniatura (CERO repetición):** el texto en miniatura debe ser de 2–3 palabras de contraste (ej. `TU MENTE TE ENGAÑA` frente al título `7 bugs de tu cerebro que sabotean tus decisiones`) y entregar siempre **3 pares A/B (Título + Texto de miniatura)** listos en `descripcion_youtube.txt`.
- **Pre-QA instantáneo de escenarios (`--preview-stages` en `34.6 s`) antes del render masivo:** Permitió detectar y corregir en 1 minuto 3 detalles críticos antes de renderizar 21,139 frames (bajar 25% altura del pico en `D_DUNNING_CURVE` para despejar cabeza del Novato, bajar `Piv_EchoRings` a `Z = 0.88` en `E_ECHO_CHAMBER` para despejar el rostro, y reencuadrar `thumb_raw_16x9.png` con Cerebro + 7 bugs + Héroe en la mitad derecha).
- **Producción 100% 3D animado en Blender 3.6 LTS (`1280×720 @ 24fps`, 4 samples Fast EEVEE → `0.51 s/f`, reanudable tras reinicio con auditoría `ffprobe`):** 72 planos animados repartidos en 7 mundos Noir originales (`A_CORE_BRAIN`, `B_SPOTLIGHT`, `C_SUNK_COST`, `D_DUNNING_CURVE`, `E_ECHO_CHAMBER`, `F_RADAR_FREQUENCY`, `G_SCALE_ANCHOR`).
- **Entregables finales en `out/largos/l03_7_bugs_cerebro/`:** `L03_7_Bugs_Cerebro_1920x1080.mp4` (`14:33`, `388.1 MB`, `1920×1080 @ 30fps`, encuadre cine limpio sin subtítulos quemados), `subtitulos_es.srt` (`2,553` palabras exactas), `miniatura_youtube_1280x720.png` (alto CTR sin repetición de título), `descripcion_youtube.txt` (con 3 pares A/B + 9 capítulos exactos) y `qa/qa_sheet_1..4_de_4.png` (36 muestras verificadas 10/10).
- **Siguiente entregable del Plan V2 (Satélite #1 del Bloque 3):** Short 3D **`S-011`** (*"Efecto Spotlight: por qué crees que todos notan tus errores (cuando nadie mira)"*, Lunes 11 ene 2027 · 18:30 UTC-5, en bucle infinito `14 → 01` empujando a `L-03`).
