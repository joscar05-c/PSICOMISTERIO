# Reglas Obligatorias de Retención Viral y Estilo 3D — PsicoMisterio

> Heredado y mejorado desde la experiencia real de `Historia en Palitos`, adaptado al **ADN Noir Psicológico en Blender 3.6 LTS** y a **YouTube + Facebook**.

---

## 1. Identidad Visual 3D en Blender 3.6 LTS (EEVEE Cinematográfico)
- **Estilo oficial:** **Personajes 3D minimalistas estilizados** (silueta humanoide limpia tipo maniquí/figura estilizada de porcelana mate o cerámica oscura/clara, cabeza lisa con ojos/cejas expresivos o visera sutil, bata blanca / abrigo / corbata según rol) dentro de **mundos 3D cinematográficos en Blender**.
- **Iluminación Noir Psicológico (clave de diferenciación):**
  - Contraste fuerte entre **sombras profundas azul petróleo (`#0B101B`)** y **luces prácticas cálidas ámbar (`#F59E0B`)**, **cian clínico (`#38BDF8`)** o **rojo de alerta (`#EF4444`)**.
  - Uso inteligente de **Bloom sutil**, **Ambient Occlusion**, **Depth of Field (DOF)** y **niebla volumétrica ligera** en EEVEE 3.6 para aspecto de minidocumental 3D de alto presupuesto.
  - **Nota de gancho en 0–2s:** Incluso en estética noir, el **primer fotograma (0–2 s) debe tener un foco luminoso de altísimo contraste** (lámpara sobre la consola, botón rojo encendido, silueta recortada con rim-light cian/ámbar) para detener el scroll al instante.
- **Limpieza de pantalla:** Cero banners enormes tapando la escena 3D. Los datos clave (ej. `65%`, `450V`, `YALE · 1961`) aparecen integrados con estética minimalista de expediente clínico o en macro 3D directo sobre el objeto protagonista.

---

## 2. Ritmo y Cámara 3D (Regla Cero Tomas Estáticas)
- **Un zoom o paneo lento NO cuenta como cambio de escena.**
- **En Shorts / Reels (40–55 s, ~105–130 palabras):**
  - Cambio REAL de plano/ángulo/escenario cada **2.2 a 4.2 segundos** (mínimo **12–16 planos distintos** por Short).
  - Alternar obligatoriamente:
    1. **Plano de impacto / ángulo bajo o macro del objeto** (`0–3 s`: consola de voltios, reloj, ojo, interruptor).
    2. **Plano general / cenital del escenario** (laboratorio, sala, mesa de experimento).
    3. **Primer plano (CU) del personaje 3D minimalista** (reacción, duda, giro de cabeza).
    4. **Plano sobre el hombro (OTS)** (personaje frente a figura de autoridad o grupo).
    5. **Plano conceptual 3D** (gráfica 3D de barras `1% vs 65%`, cerebro iluminado, fichas cayendo en dominó).
- **En Videos Largos (8–12 min):**
  - Cambio real de plano/escena cada **4 a 6 segundos** (mínimo **60+ planos/escenas distintas** por documental) + re-hooks narrativos cada 35–45 segundos.

---

## 3. Estructura Narrativa de Alta Retención (>75% en los primeros 3 s)
- **Gancho Explosivo (`0–3 s`):** Cero saludos, cero *"¿Sabías que...?"*, cero intros con logo. Abrir en el segundo `0.0` con una cifra imposible, paradoja psicológica o escena en tensión máxima (*"40 psiquiatras juraron que menos del 1% llegaría al final... se equivocaron por 64 puntos."*).
- **3 Actos en Shorts:**
  - `0–14 s`: Shock / experimento / fenómeno visible en 3D.
  - `14–32 s`: Giro psicológico (*"Pero lo aterrador no fue la máquina..."* / mecanismo invisible revelado).
  - `32–48 s`: Aplicación directa a la vida cotidiana del espectador + cierre en bucle o CTA limpio hacia el Video Largo relacionado.

---

## 4. Voz, Subtítulos Palabra por Palabra y Sonido
- **Voz oficial confirmada:** `es-ES-AlvaroNeural` (`03_alvaro_es_misterio`, `rate="+6%"`, `pitch="-2Hz"`, con `boundary="WordBoundary"` vía `scripts/audio/tts_engine.mjs` en Node.js — costo \$0 y escritura directa en disco real). Recortar pausas muertas (`> 0.14 s`) sin perder la tensión dramática.
- **Subtítulos limpios en Remotion:**
  - **Shorts/Reels:** posición fija en zona segura (`66%–68%` desde arriba, libre de la UI de YouTube Shorts y Facebook Reels), **1 a 3 palabras por golpe**, tipografía sans-serif gruesa blanca con sombra/contorno limpio y palabras clave en **ámbar `#F59E0B`**, **cian `#38BDF8`** o **rojo alerta `#EF4444`**.
- **Diseño Sonoro (100% 0% copyright):**
  - Música atmosférica / pulso *dark ambient* / tensión documental original al **10%–13%**.
  - SFX puntuales en cada corte de plano y revelación (`sub_boom`, `switch_click`, `heartbeat`, `whoosh_dark`, `electrical_hum`, `ding_clinical`).

---

## 5. Flujo Técnico Estándar (Blender 3.6 + Remotion)
1. **Guion + Audio (`scripts/audio/`):** Genera locución `.mp3` + timestamps `WordBoundary` (`audioManifest.json`) + SFX/BGM.
2. **Escenas 3D en Blender 3.6 LTS (`blender/escenas/`):** Script Python `bpy` construye la escena, personajes 3D minimalistas, iluminación EEVEE y cámaras; renderiza clips `1080×1920 @ 30fps` (Shorts) o `1920×1080 @ 30fps` (Largos) + **renders HD `1080×1350` para posts/carruseles de Facebook** y miniaturas.
3. **Montaje Final en Remotion (`src/`):** Ensambla los clips de Blender, agrega subtítulos exactos `WordBoundary`, micro-HUD de expediente, SFX y música, y exporta el `.mp4` final directo a `out/shorts/` o `out/largos/`.
4. **QA Visual Obligatorio:** Extraer tira de fotogramas (`qa/`) y verificar iluminación, encuadre 9:16, zona segura de subtítulos y fluidez antes de dar por listo cualquier video.

---

## 6. Regla Permanente de Metadatos Completos (6 Secciones Obligatorias)
**TODOS** los videos de `PsicoMisterio` (Largos y Shorts) deben entregar su archivo `descripcion_redes.txt` / `descripcion_youtube.txt` con las **6 secciones completas listas para copiar y pegar**:
1. `PROGRAMACIÓN RECOMENDADA` (fecha exacta Plan V2, hora UTC-5, rol ancla o Video Relacionado obligatorio desde el segundo 1 + horario Facebook).
2. `AUDIO EN YOUTUBE STUDIO / FACEBOOK REELS / TIKTOK` (subir directo sin música de biblioteca, 0% copyright, 100% ingresos).
3. `OPCIONES DE TÍTULO (3 opciones de alto CTR)` (Recomendado, Shock directo, Curiosidad/Misterio).
4. `DESCRIPCIÓN COMPLETA + CAPÍTULOS AUTOMÁTICOS (en Largos) + HASHTAGS` (versión YouTube + versión corta para Facebook Reels).
5. `ETIQUETAS / TAGS` (YouTube Studio → Mostrar más → Etiquetas, separadas por coma).
6. `COMENTARIO FIJADO` (pregunta psicológica provocadora para disparar debate y retención).
