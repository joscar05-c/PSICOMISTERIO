/**
 * generar_l02_audio.mjs — Productor maestro de guion, narracion (AlvaroNeural + WordBoundary),
 * subtitulos SRT exactos para YouTube Studio, BGM documental Noir 0% copyright, SFX
 * y manifiesto sincronizado para L-02 (Expediente #02: El Experimento de Asch, 1951).
 *
 * REGLA CRITICA: Todos los archivos en disco real son escritos por Node.js (ffmpeg -> pipe:1).
 */

import fs from "node:fs";
import path from "node:path";
import { execFileSync, spawnSync } from "node:child_process";
import { synthesizeToDisk } from "./tts_engine.mjs";
import {
  generateSubBoom,
  generateWhooshDark,
  generateHeartbeat,
  generateDingClinical,
  generateSwitchClick,
} from "./sound_designer.mjs";

const ROOT = process.cwd();
const AUDIO_DIR = path.join(ROOT, "public", "audio", "l02");
const BEATS_DIR = path.join(AUDIO_DIR, "beats");
const SFX_DIR = path.join(AUDIO_DIR, "sfx");
const MANIFEST_PATH = path.join(ROOT, "src", "largos", "l02", "l02_manifest.json");
const OUT_DIR = path.join(ROOT, "out", "largos", "l02_experimento_asch");
const SRT_PATH = path.join(OUT_DIR, "subtitulos_es.srt");

fs.mkdirSync(BEATS_DIR, { recursive: true });
fs.mkdirSync(SFX_DIR, { recursive: true });
fs.mkdirSync(path.dirname(MANIFEST_PATH), { recursive: true });
fs.mkdirSync(OUT_DIR, { recursive: true });

const VOICE = "es-ES-AlvaroNeural";
const RATE = "+6%";
const PITCH = "-2Hz";

const CHAPTERS = [
  { id: 0, code: "PRÓLOGO", title: "La Prueba Que Nadie Debería Fallar", accent: "amber" },
  { id: 1, code: "CAPÍTULO 01", title: "La Trampa de Swarthmore (1951)", accent: "cyan" },
  { id: 2, code: "CAPÍTULO 02", title: "El Veredicto: 75% Contra Sus Propios Ojos", accent: "red" },
  { id: 3, code: "CAPÍTULO 03", title: "El Número Mágico y el Poder de Un Solo Aliado", accent: "amber" },
  { id: 4, code: "CAPÍTULO 04", title: "Dentro del Cerebro: ¿Mienten o Dejan de Ver?", accent: "cyan" },
  { id: 5, code: "CAPÍTULO 05", title: "La Sala de Asch Hoy (y su Vínculo con Milgram)", accent: "red" },
  { id: 6, code: "CAPÍTULO 06", title: "El Antídoto: Cómo Romper el Hechizo", accent: "emerald" },
];

/**
 * 96 planos 3D animados (cada uno ~5.5–6.5s -> documental completo de ~9:30–10:15 min).
 * stage: A_SWARTHMORE | B_LINES | C_DATA | D_ALLY | E_BRAIN | F_MODERN | G_ANTIDOTE
 * overlay: opcional para motion graphics limpios 16:9 (tarjetas de Asch, estadisticas, citas).
 */
const BEATS = [
  // =========================================================================
  // CAPITULO 0: PROLOGO / GANCHO EXPLOSIVO (01 - 07)
  // =========================================================================
  {
    id: "01_hook_tres_lineas",
    chapter: 0,
    stage: "B_LINES",
    text: "Mira estas tres líneas durante un segundo. ¿Cuál de ellas tiene exactamente la misma longitud que la línea de la izquierda?",
    hudTag: "EXPEDIENTE #02 · PRUEBA VISUAL",
    overlay: { type: "asch_card", standard: 0.62, lines: [0.38, 0.62, 0.88], highlight: "B", label: "ENSAYO DE REFERENCIA · ¿A, B O C?" },
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.0, volume: 0.65 }],
  },
  {
    id: "02_hook_respuesta_obvia",
    chapter: 0,
    stage: "B_LINES",
    text: "Es obvio, ¿verdad? Hasta un niño de cinco años señalaría la respuesta correcta sin dudar medio segundo.",
    hudTag: "PERCEPCIÓN DIRECTA",
    overlay: { type: "stat", value: "99.3%", label: "ACIERTO CUANDO ESTÁS SOLO", color: "cyan" },
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.2, volume: 0.45 }],
  },
  {
    id: "03_hook_sala_1951",
    chapter: 0,
    stage: "A_SWARTHMORE",
    text: "Pero en 1951, en un aula silenciosa de Pensilvania, el psicólogo Solomon Asch sentó a ciento veintitrés estudiantes inteligentes frente a esas mismas tarjetas.",
    hudTag: "SWARTHMORE COLLEGE · 1951",
    overlay: null,
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.45 }],
  },
  {
    id: "04_hook_siete_extranos",
    chapter: 0,
    stage: "A_SWARTHMORE",
    text: "No los amenazó. No les ofreció dinero. Ni siquiera había una bata blanca dando órdenes. Solo colocó a siete desconocidos alrededor de la misma mesa.",
    hudTag: "CERO AMENAZAS · CERO PREMIOS",
    overlay: null,
    sfx: [{ file: "heartbeat.wav", offsetSec: 0.4, volume: 0.45 }],
  },
  {
    id: "05_hook_75_por_ciento",
    chapter: 0,
    stage: "C_DATA",
    text: "El resultado sacudió a la psicología moderna: tres de cada cuatro personas negaron lo que veían con sus propios ojos y repitieron en voz alta una mentira evidente.",
    hudTag: "RESULTADO HISTÓRICO",
    overlay: { type: "stat", value: "75%", label: "CEDIÓ ANTE EL GRUPO AL MENOS UNA VEZ", color: "red" },
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.1, volume: 0.72 }],
  },
  {
    id: "06_hook_giro_neuro",
    chapter: 0,
    stage: "E_BRAIN",
    text: "Pero lo más inquietante no ocurrió en 1951. Cincuenta y cuatro años después, un escáner cerebral reveló algo escalofriante: muchos de ellos no estaban fingiendo.",
    hudTag: "GIRO NEUROLÓGICO · 2005",
    overlay: null,
    sfx: [{ file: "alarm_pulse.wav", offsetSec: 0.3, volume: 0.55 }],
  },
  {
    id: "07_hook_promesa",
    chapter: 0,
    stage: "A_SWARTHMORE",
    text: "Hoy abrimos el Expediente cero dos: cómo siete extraños pueden reescribir tu realidad en segundos, y la regla exacta para blindar tu criterio.",
    hudTag: "EXPEDIENTE #02 · ASCH 1951",
    overlay: { type: "quote", text: "«La mayoría de las personas prefieren equivocarse en grupo que tener razón en soledad.»", author: "EXPEDIENTE #02 · PSICOMISTERIO" },
    sfx: [{ file: "chapter_chime.wav", offsetSec: 0.0, volume: 0.55 }],
    pauseAfter: 0.65,
  },

  // =========================================================================
  // CAPITULO 1: LA TRAMPA DE SWARTHMORE, 1951 (08 - 22)
  // =========================================================================
  {
    id: "08_c1_contexto_asch",
    chapter: 1,
    stage: "A_SWARTHMORE",
    text: "Para entender por qué este experimento es tan perturbador, primero hay que desmontar un mito: Solomon Asch NO diseñó esta prueba para demostrar que somos ovejas.",
    hudTag: "CAPÍTULO 01 · EL ORIGEN",
    chapterIntro: true,
    overlay: null,
    sfx: [{ file: "chapter_chime.wav", offsetSec: 0.0, volume: 0.50 }],
  },
  {
    id: "09_c1_hipotesis_original",
    chapter: 1,
    stage: "B_LINES",
    text: "De hecho, Asch creía exactamente lo contrario. Estaba convencido de que cuando la realidad física es clara e indiscutible, el ser humano defiende la verdad.",
    hudTag: "HIPÓTESIS INICIAL DE ASCH",
    overlay: null,
    sfx: [],
  },
  {
    id: "10_c1_critica_sherif",
    chapter: 1,
    stage: "B_LINES",
    text: "Años antes, otros psicólogos habían logrado influir en personas usando ilusiones ópticas borrosas en la oscuridad. Asch pensó que eso era fácil porque nadie sabía la respuesta.",
    hudTag: "AMBIGÜEDAD VS REALIDAD CLARA",
    overlay: null,
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.38 }],
  },
  {
    id: "11_c1_diseno_brutal",
    chapter: 1,
    stage: "B_LINES",
    text: "Así que creó la tarea más simple del mundo: comparar una línea negra de referencia con tres líneas etiquetadas como A, B y C. Sin trucos ópticos. Sin ambigüedad.",
    hudTag: "DISEÑO EXPERIMENTAL",
    overlay: { type: "asch_card", standard: 0.78, lines: [0.42, 0.78, 0.56], highlight: null, label: "SIN ILUSIONES ÓPTICAS · DIFERENCIA EVIDENTE" },
    sfx: [{ file: "card_flip.wav", offsetSec: 0.15, volume: 0.55 }],
  },
  {
    id: "12_c1_la_invitacion",
    chapter: 1,
    stage: "A_SWARTHMORE",
    text: "Al participante real se le decía que venía a una prueba rutinaria de percepción visual junto a otros siete estudiantes universitarios.",
    hudTag: "LA FACHADA DEL ESTUDIO",
    overlay: null,
    sfx: [],
  },
  {
    id: "13_c1_siete_actores",
    chapter: 1,
    stage: "A_SWARTHMORE",
    text: "Lo que el voluntario ignoraba era que los otros siete hombres sentados a su lado eran actores entrenados en secreto por el propio Asch.",
    hudTag: "7 CÓMPLICES ENCUBIERTOS",
    overlay: { type: "stat", value: "7 vs 1", label: "SIETE ACTORES CONTRA UN SOLO SUJETO REAL", color: "amber" },
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.15, volume: 0.58 }],
  },
  {
    id: "14_c1_silla_numero_siete",
    chapter: 1,
    stage: "A_SWARTHMORE",
    text: "La posición en la mesa tampoco era casualidad. Al sujeto real siempre se le asignaba el penúltimo asiento: la silla número siete.",
    hudTag: "INGENIERÍA ESPACIAL · SILLA #7",
    overlay: null,
    sfx: [{ file: "switch_click.wav", offsetSec: 0.2, volume: 0.50 }],
  },
  {
    id: "15_c1_por_que_silla_7",
    chapter: 1,
    stage: "A_SWARTHMORE",
    text: "Esa ubicación era letal: significaba que antes de abrir la boca, debía escuchar seis respuestas consecutivas en voz alta... y aún quedaba una última voz detrás de él.",
    hudTag: "PRESIÓN EN CASCADA",
    overlay: null,
    sfx: [],
  },
  {
    id: "16_c1_ensayo_uno_calma",
    chapter: 1,
    stage: "A_SWARTHMORE",
    text: "Comienza el experimento. Se muestra la primera tarjeta. Los seis primeros responden correctamente. El sujeto en la silla siete responde igual y se relaja.",
    hudTag: "ENSAYO 01 / 18 · NEUTRAL",
    overlay: { type: "asch_card", standard: 0.50, lines: [0.50, 0.76, 0.30], highlight: "A", label: "ENSAYO 01 · TODOS COINCIDEN EN «A»" },
    sfx: [{ file: "card_flip.wav", offsetSec: 0.1, volume: 0.50 }, { file: "ding_clinical.wav", offsetSec: 2.2, volume: 0.35 }],
  },
  {
    id: "17_c1_ensayo_dos_confianza",
    chapter: 1,
    stage: "A_SWARTHMORE",
    text: "Segunda tarjeta. Otra vez, todos aciertan en perfecta armonía. El cerebro del participante baja la guardia: está rodeado de gente normal con buena vista.",
    hudTag: "ENSAYO 02 / 18 · CONFIANZA",
    overlay: null,
    sfx: [{ file: "card_flip.wav", offsetSec: 0.05, volume: 0.45 }],
  },
  {
    id: "18_c1_ensayo_tres_trampa",
    chapter: 1,
    stage: "A_SWARTHMORE",
    text: "Y entonces llega el ensayo número tres. La respuesta correcta es claramente la línea B. Pero el primer actor, con tono aburrido y seguro, dice: «Línea C».",
    hudTag: "ENSAYO 03 / 18 · PRIMER CRÍTICO",
    overlay: { type: "asch_card", standard: 0.64, lines: [0.35, 0.64, 0.90], highlight: "C_WRONG", label: "ENSAYO CRÍTICO · EL GRUPO ELIGE «C»" },
    sfx: [{ file: "card_flip.wav", offsetSec: 0.05, volume: 0.55 }, { file: "sub_boom.wav", offsetSec: 3.1, volume: 0.62 }],
  },
  {
    id: "19_c1_efecto_domino_voces",
    chapter: 1,
    stage: "A_SWARTHMORE",
    text: "El participante sonríe pensando que el primero se distrajo. Pero el segundo actor responde sin parpadear: «C». El tercero dice: «C». El cuarto: «C».",
    hudTag: "UNANIMIDAD ARTIFICIAL",
    overlay: null,
    sfx: [{ file: "heartbeat.wav", offsetSec: 0.8, volume: 0.55 }],
  },
  {
    id: "20_c1_cinco_y_seis",
    chapter: 1,
    stage: "A_SWARTHMORE",
    text: "El quinto y el sexto repiten exactamente la misma letra con absoluta serenidad. Nadie duda. Nadie bromea. Todos miran la línea gigante y juran que es igual a la mediana.",
    hudTag: "6 DE 6 EN CONTRA DE TUS OJOS",
    overlay: null,
    sfx: [{ file: "heartbeat.wav", offsetSec: 0.2, volume: 0.65 }],
  },
  {
    id: "21_c1_silencio_silla_7",
    chapter: 1,
    stage: "A_SWARTHMORE",
    text: "Se hace un silencio espeso en la habitación. El experimentador anota en silencio. Seis cabezas giran despacio hacia la silla número siete.",
    hudTag: "EL TURNO DEL SUJETO",
    overlay: null,
    sfx: [{ file: "alarm_pulse.wav", offsetSec: 0.3, volume: 0.52 }],
  },
  {
    id: "22_c1_pregunta_espectador",
    chapter: 1,
    stage: "A_SWARTHMORE",
    text: "Tienes cinco segundos para hablar delante de siete desconocidos. Tus ojos ven B, pero toda la sala dijo C. ¿Qué sale realmente de tu boca?",
    hudTag: "CONFLICTO INTERNO",
    overlay: null,
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.45 }],
    pauseAfter: 0.65,
  },

  // =========================================================================
  // CAPITULO 2: EL VEREDICTO — 75% CONTRA SUS PROPIOS OJOS (23 - 36)
  // =========================================================================
  {
    id: "23_c2_reacciones_fisicas",
    chapter: 2,
    stage: "A_SWARTHMORE",
    text: "Las notas originales de Asch describen escenas casi cinematográficas. Al llegar su turno, los estudiantes abrían los ojos de par en par, se inclinaban sobre la mesa y entrecerraban la vista.",
    hudTag: "CAPÍTULO 02 · EL VEREDICTO",
    chapterIntro: true,
    overlay: null,
    sfx: [{ file: "chapter_chime.wav", offsetSec: 0.0, volume: 0.50 }],
  },
  {
    id: "24_c2_sudor_y_duda",
    chapter: 2,
    stage: "A_SWARTHMORE",
    text: "Algunos empezaban a sudar en cuestión de segundos. Otros soltaban una risa nerviosa o murmuraban: «¿Estamos mirando la misma tarjeta?» antes de ceder.",
    hudTag: "ESTRÉS FISIOLÓGICO INMEDIATO",
    overlay: null,
    sfx: [{ file: "heartbeat.wav", offsetSec: 0.3, volume: 0.52 }],
  },
  {
    id: "25_c2_grupo_control",
    chapter: 2,
    stage: "C_DATA",
    text: "Para saber si la prueba era difícil, Asch evaluó primero a un grupo de control respondiendo a solas. El margen de error fue ridículo: menos del uno por ciento.",
    hudTag: "GRUPO CONTROL (A SOLAS)",
    overlay: { type: "stat", value: "< 1%", label: "TASA DE ERROR SIN PRESIÓN SOCIAL (0.7%)", color: "cyan" },
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.25, volume: 0.48 }],
  },
  {
    id: "26_c2_doce_ensayos_criticos",
    chapter: 2,
    stage: "B_LINES",
    text: "De los dieciocho ensayos de cada sesión, doce eran pruebas críticas donde los siete actores mentían al unísono. Doce asaltos psicológicos seguidos.",
    hudTag: "12 ENSAYOS CRÍTICOS POR SESIÓN",
    overlay: null,
    sfx: [{ file: "card_flip.wav", offsetSec: 0.1, volume: 0.50 }],
  },
  {
    id: "27_c2_cifra_37_pct",
    chapter: 2,
    stage: "C_DATA",
    text: "Cuando los actores mintieron, la tasa de error se disparó de casi cero hasta un treinta y seis punto ocho por ciento. Más de una de cada tres respuestas fue una mentira.",
    hudTag: "TASA GLOBAL DE CONFORMIDAD",
    overlay: { type: "stat", value: "36.8%", label: "DE TODAS LAS RESPUESTAS CRÍTICAS FUERON FALSAS", color: "amber" },
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.2, volume: 0.65 }],
  },
  {
    id: "28_c2_cifra_75_pct",
    chapter: 2,
    stage: "C_DATA",
    text: "Y al contar cuántos participantes cedieron al menos una vez durante la sesión, la cifra alcanzó el setenta y cinco por ciento. Tres de cada cuatro humanos.",
    hudTag: "CONFORMIDAD ACUMULADA",
    overlay: { type: "stat", value: "75%", label: "3 DE CADA 4 NEGARON LA REALIDAD", color: "red" },
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.1, volume: 0.72 }],
  },
  {
    id: "29_c2_extremos_conformistas",
    chapter: 2,
    stage: "D_ALLY",
    text: "Aproximadamente un cinco por ciento se rindió en absolutamente todas las rondas, negando doce veces seguidas líneas que diferían por varios centímetros.",
    hudTag: "CONFORMIDAD TOTAL (5%)",
    overlay: null,
    sfx: [],
  },
  {
    id: "30_c2_el_25_independiente",
    chapter: 2,
    stage: "D_ALLY",
    text: "Solo el veinticinco por ciento resistió de principio a fin sin dar nunca una respuesta falsa. Pero cuidado: tampoco fue un paseo tranquilo para ellos.",
    hudTag: "LA MINORÍA RESISTENTE (25%)",
    overlay: { type: "stat", value: "25%", label: "RESISTIÓ LOS 12 ENSAYOS SIN CEDER", color: "emerald" },
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.15, volume: 0.48 }],
  },
  {
    id: "31_c2_costo_de_resistir",
    chapter: 2,
    stage: "A_SWARTHMORE",
    text: "Incluso los estudiantes independientes confesaron después haberse sentido aislados, ansiosos y convencidos de que algo andaba mal con sus ojos o con su mente.",
    hudTag: "EL PRECIO DE DISENTIR",
    overlay: null,
    sfx: [],
  },
  {
    id: "32_c2_sorpresa_de_asch",
    chapter: 2,
    stage: "C_DATA",
    text: "El propio Solomon Asch quedó perplejo. Había entrado al laboratorio esperando celebrar la independencia humana y salió con la prueba de cuán frágil es nuestro criterio.",
    hudTag: "LA PARADOJA DE ASCH",
    overlay: { type: "quote", text: "«Que jóvenes inteligentes y bienintencionados estén dispuestos a llamar blanco a lo negro es motivo de seria preocupación.»", author: "SOLOMON ASCH · SCIENTIFIC AMERICAN, 1955" },
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.42 }],
  },
  {
    id: "33_c2_sin_autoridad",
    chapter: 2,
    stage: "D_ALLY",
    text: "Piénsalo bien: nadie los castigaría por discrepar. No perderían un empleo ni una calificación. Eran siete desconocidos que probablemente jamás volverían a ver.",
    hudTag: "PRESIÓN SIN COACCIÓN",
    overlay: null,
    sfx: [],
  },
  {
    id: "34_c2_pregunta_mecanica",
    chapter: 2,
    stage: "C_DATA",
    text: "Si siete extraños sin ningún poder lograron doblar al setenta y cinco por ciento en una línea de tinta, ¿qué sucede cuando la presión viene de amigos, jefes o redes sociales?",
    hudTag: "DE LA TINTA A LA VIDA REAL",
    overlay: null,
    sfx: [{ file: "alarm_pulse.wav", offsetSec: 0.2, volume: 0.48 }],
  },
  {
    id: "35_c2_rehook_variaciones",
    chapter: 2,
    stage: "D_ALLY",
    text: "Pero Asch no cerró el expediente aquí. Decidió desarmar el fenómeno pieza por pieza, cambiando una sola variable en cada sala nueva.",
    hudTag: "INGENIERÍA DEL EXPERIMENTO",
    overlay: null,
    sfx: [{ file: "switch_click.wav", offsetSec: 0.15, volume: 0.50 }],
  },
  {
    id: "36_c2_transicion_c3",
    chapter: 2,
    stage: "C_DATA",
    text: "Y lo que descubrió sobre el tamaño del grupo... y sobre el poder de una sola persona que se atreve a hablar, cambió la psicología social para siempre.",
    hudTag: "DOS HALLAZGOS DECISIVOS",
    overlay: null,
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.45 }],
    pauseAfter: 0.65,
  },

  // =========================================================================
  // CAPITULO 3: EL NUMERO MAGICO Y EL PODER DE UN SOLO ALIADO (37 - 51)
  // =========================================================================
  {
    id: "37_c3_pregunta_tamano",
    chapter: 3,
    stage: "C_DATA",
    text: "Primera pregunta de Asch: ¿cuántas personas hacen falta en una habitación para doblegar tu criterio? ¿Diez? ¿Veinte? ¿Una multitud?",
    hudTag: "CAPÍTULO 03 · EL NÚMERO MÁGICO",
    chapterIntro: true,
    overlay: null,
    sfx: [{ file: "chapter_chime.wav", offsetSec: 0.0, volume: 0.50 }],
  },
  {
    id: "38_c3_un_complice",
    chapter: 3,
    stage: "C_DATA",
    text: "Cuando dejó al participante frente a un solo actor mintiendo, casi nadie cedió. La conformidad fue de apenas un tres por ciento. Uno contra uno, confías en tus ojos.",
    hudTag: "1 CÓMPLICE → 3%",
    overlay: { type: "stat", value: "3%", label: "CONFORMIDAD CON 1 SOLO CÓMPLICE", color: "cyan" },
    sfx: [{ file: "switch_click.wav", offsetSec: 0.15, volume: 0.48 }],
  },
  {
    id: "39_c3_dos_complices",
    chapter: 3,
    stage: "C_DATA",
    text: "Con dos cómplices de acuerdo en la mentira, la presión se empezó a sentir y la tasa saltó de golpe al trece por ciento.",
    hudTag: "2 CÓMPLICES → 13%",
    overlay: { type: "stat", value: "13%", label: "CONFORMIDAD CON 2 CÓMPLICES", color: "amber" },
    sfx: [{ file: "switch_click.wav", offsetSec: 0.15, volume: 0.50 }],
  },
  {
    id: "40_c3_tres_numero_magico",
    chapter: 3,
    stage: "C_DATA",
    text: "Pero al añadir un tercer cómplice ocurrió el punto de quiebre. Con apenas tres voces unánimes, la conformidad explotó hasta casi el treinta y dos por ciento.",
    hudTag: "EL NÚMERO MÁGICO · 3 PERSONAS",
    overlay: { type: "stat", value: "3 = 32%", label: "CON SOLO 3 PERSONAS EL EFECTO EXPLOTA", color: "red" },
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.2, volume: 0.72 }],
  },
  {
    id: "41_c3_meseta_15",
    chapter: 3,
    stage: "C_DATA",
    text: "Lo más asombroso llegó después: Asch subió la apuesta a cuatro, ocho y hasta quince actores en la sala. El porcentaje apenas se movió de ese techo del treinta y cinco por ciento.",
    hudTag: "EFECTO MESETA (3 → 15)",
    overlay: null,
    sfx: [],
  },
  {
    id: "42_c3_leccion_tres",
    chapter: 3,
    stage: "D_ALLY",
    text: "Grábate este dato: tu cerebro no necesita un estadio entero para dudar de sí mismo. Tres personas coordinadas activan prácticamente toda la presión tribal que eres capaz de sentir.",
    hudTag: "TRES VOCES BASTAN",
    overlay: null,
    sfx: [{ file: "alarm_pulse.wav", offsetSec: 0.2, volume: 0.46 }],
  },
  {
    id: "43_c3_experimento_aliado",
    chapter: 3,
    stage: "D_ALLY",
    text: "Pero entonces Asch hizo su variación más esperanzadora. Volvió a llenar la sala de cómplices, salvo por un detalle: instruyó a UNO solo de ellos para que dijera la verdad.",
    hudTag: "VARIACIÓN DEL ALIADO SOLITARIO",
    overlay: null,
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.45 }],
  },
  {
    id: "44_c3_desplome_5_5",
    chapter: 3,
    stage: "C_DATA",
    text: "El hechizo se rompió al instante. Con un único aliado en toda la habitación, la conformidad se desplomó desde el treinta y siete por ciento hasta apenas un cinco punto cinco por ciento.",
    hudTag: "COLAPSO DE LA PRESIÓN SOCIAL",
    overlay: { type: "stat", value: "37% → 5.5%", label: "UN SOLO ALIADO DESTRUYE EL 80% DE LA CONFORMIDAD", color: "emerald" },
    sfx: [{ file: "shatter_relief.wav", offsetSec: 0.15, volume: 0.65 }],
  },
  {
    id: "45_c3_aliado_equivocado",
    chapter: 3,
    stage: "D_ALLY",
    text: "Y aquí viene el giro más genial de todo el estudio: en otra sala, el disidente NO decía la respuesta correcta, sino una tercera respuesta también equivocada, distinta a la mayoría.",
    hudTag: "GIRO INESPERADO · DISIDENTE ERRÓNEO",
    overlay: null,
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.15, volume: 0.45 }],
  },
  {
    id: "46_c3_unanimidad_clave",
    chapter: 3,
    stage: "D_ALLY",
    text: "¿Qué pasó? La conformidad volvió a derrumbarse hasta el nueve por ciento. La clave no era tener respaldo para tu respuesta; la clave era que se había roto la unanimidad.",
    hudTag: "UNANIMIDAD VS MAYORÍA",
    overlay: { type: "stat", value: "9%", label: "INCLUSO UN DISIDENTE EQUIVOCADO ROMPE EL HECHIZO", color: "cyan" },
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.15, volume: 0.60 }],
  },
  {
    id: "47_c3_aliado_se_va",
    chapter: 3,
    stage: "D_ALLY",
    text: "Más aún: cuando Asch hizo que ese único aliado abandonara la sala a mitad de la prueba, la presión regresó de golpe y los sujetos volvieron a ceder casi al nivel original.",
    hudTag: "RETORNO DE LA UNANIMIDAD",
    overlay: null,
    sfx: [{ file: "heartbeat.wav", offsetSec: 0.3, volume: 0.50 }],
  },
  {
    id: "48_c3_respuesta_privada",
    chapter: 3,
    stage: "D_ALLY",
    text: "En una última variación brillante, los siete actores seguían mintiendo en voz alta, pero el sujeto real ya no hablaba: escribía su respuesta en secreto en un papel.",
    hudTag: "VARIACIÓN EN PRIVADO",
    overlay: null,
    sfx: [{ file: "card_flip.wav", offsetSec: 0.2, volume: 0.50 }],
  },
  {
    id: "49_c3_caida_en_papel",
    chapter: 3,
    stage: "C_DATA",
    text: "Al eliminar la mirada pública del grupo, la conformidad cayó dos tercios de inmediato. Cuando nadie puede juzgarte en voz alta, recuperas tus ojos casi por completo.",
    hudTag: "SIN MIRADA PÚBLICA",
    overlay: { type: "stat", value: "-66%", label: "CAÍDA DE CONFORMIDAD AL RESPONDER POR ESCRITO", color: "emerald" },
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.2, volume: 0.50 }],
  },
  {
    id: "50_c3_entrevista_post",
    chapter: 3,
    stage: "A_SWARTHMORE",
    text: "Sin embargo, cuando Asch entrevistó en privado a los que sí habían cedido, descubrió algo que lo dejó helado: no todos lo hacían por miedo a quedar mal.",
    hudTag: "LAS ENTREVISTAS POSTERIORES",
    overlay: null,
    sfx: [],
  },
  {
    id: "51_c3_rehook_cerebro",
    chapter: 3,
    stage: "E_BRAIN",
    text: "Una minoría aseguraba con sinceridad que, al escuchar al grupo, la línea equivocada les había parecido igual. Durante décadas nadie supo si decían la verdad... hasta que llegó el escáner cerebral.",
    hudTag: "EL MISTERIO DE 54 AÑOS",
    overlay: null,
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.48 }],
    pauseAfter: 0.65,
  },

  // =========================================================================
  // CAPITULO 4: DENTRO DEL CEREBRO — ¿MIENTEN O DEJAN DE VER? (52 - 65)
  // =========================================================================
  {
    id: "52_c4_dos_motores",
    chapter: 4,
    stage: "E_BRAIN",
    text: "La psicología social identificó dos fuerzas distintas que secuestran tu criterio en una sala de Asch: la influencia normativa y la influencia informativa.",
    hudTag: "CAPÍTULO 04 · NEUROCIENCIA",
    chapterIntro: true,
    overlay: null,
    sfx: [{ file: "chapter_chime.wav", offsetSec: 0.0, volume: 0.50 }],
  },
  {
    id: "53_c4_normativa",
    chapter: 4,
    stage: "A_SWARTHMORE",
    text: "La influencia normativa es el miedo al rechazo. Por dentro sabes perfectamente que la línea es B, pero dices C para no parecer extraño, terco o conflictivo.",
    hudTag: "FUERZA 01 · INFLUENCIA NORMATIVA",
    overlay: { type: "quote", text: "«Sé que tengo razón, pero no quiero ser el único raro de la sala.»", author: "INFLUENCIA NORMATIVA · CUMPLIMIENTO PÚBLICO" },
    sfx: [],
  },
  {
    id: "54_c4_informativa",
    chapter: 4,
    stage: "B_LINES",
    text: "La influencia informativa es más sutil y peligrosa. Tu cerebro asume que si seis personas serias ven C, quizá tu perspectiva falla y ellas poseen mejor información.",
    hudTag: "FUERZA 02 · INFLUENCIA INFORMATIVA",
    overlay: { type: "quote", text: "«No pueden estar todos equivocados... seguro estoy mirando mal.»", author: "INFLUENCIA INFORMATIVA · DUDA INTERNA" },
    sfx: [{ file: "heartbeat.wav", offsetSec: 0.4, volume: 0.45 }],
  },
  {
    id: "55_c4_berns_2005",
    chapter: 4,
    stage: "E_BRAIN",
    text: "En el año 2005, el neurocientífico Gregory Berns, de la Universidad de Emory, decidió resolver el enigma definitivo usando resonancia magnética funcional en tiempo real.",
    hudTag: "EMORY UNIVERSITY · BERNS 2005",
    overlay: null,
    sfx: [{ file: "switch_click.wav", offsetSec: 0.2, volume: 0.52 }],
  },
  {
    id: "56_c4_diseno_fmri",
    chapter: 4,
    stage: "E_BRAIN",
    text: "Replicó el experimento de Asch dentro de un escáner cerebral mientras los voluntarios comparaban figuras geométricas en tres dimensiones y escuchaban respuestas falsas de un grupo.",
    hudTag: "ASCH DENTRO DE UN ESCÁNER fMRI",
    overlay: null,
    sfx: [{ file: "alarm_pulse.wav", offsetSec: 0.3, volume: 0.42 }],
  },
  {
    id: "57_c4_hipotesis_prefrontal",
    chapter: 4,
    stage: "E_BRAIN",
    text: "Si la gente solo mentía por educación, el escáner debería haber iluminado la corteza prefrontal: la zona del cálculo consciente, la estrategia social y la decisión voluntaria.",
    hudTag: "PREDICCIÓN · CORTEZA PREFRONTAL",
    overlay: null,
    sfx: [],
  },
  {
    id: "58_c4_bomba_corteza_visual",
    chapter: 4,
    stage: "E_BRAIN",
    text: "Pero la pantalla mostró un bombazo científico. Cuando los participantes cedían al error del grupo, la región que cambiaba drásticamente era la corteza occipital y parietal.",
    hudTag: "HALLAZGO · CORTEZA VISUAL",
    overlay: { type: "stat", value: "CORTEZA VISUAL", label: "LA PRESIÓN SOCIAL ALTERA LA PERCEPCIÓN MISMA", color: "cyan" },
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.15, volume: 0.72 }],
  },
  {
    id: "59_c4_que_significa_visual",
    chapter: 4,
    stage: "E_BRAIN",
    text: "Esas son las áreas encargadas de la percepción visual y la rotación espacial. Dicho sin rodeos: la presión social no solo modifica lo que dices; puede alterar lo que tu cerebro procesa que está viendo.",
    hudTag: "DISTORSIÓN PERCEPTIVA REAL",
    overlay: null,
    sfx: [],
  },
  {
    id: "60_c4_amigdala_resistir",
    chapter: 4,
    stage: "E_BRAIN",
    text: "Y espera a ver qué ocurrió en el cerebro de los valientes que SÍ se atrevieron a llevarle la contraria al grupo y decir la verdad.",
    hudTag: "EL CEREBRO DEL DISIDENTE",
    overlay: null,
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.45 }],
  },
  {
    id: "61_c4_fuego_amigdala",
    chapter: 4,
    stage: "E_BRAIN",
    text: "En el instante exacto de disentir, se encendió en rojo brillante la amígdala: el centro cerebral del miedo, la alarma y el dolor emocional ante una amenaza.",
    hudTag: "ACTIVACIÓN DE LA AMÍGDALA",
    overlay: { type: "stat", value: "AMÍGDALA", label: "DISENTIR ACTIVA EL CIRCUITO CEREBRAL DEL MIEDO", color: "red" },
    sfx: [{ file: "alarm_pulse.wav", offsetSec: 0.15, volume: 0.65 }, { file: "heartbeat.wav", offsetSec: 1.4, volume: 0.55 }],
  },
  {
    id: "62_c4_origen_evolutivo",
    chapter: 4,
    stage: "D_ALLY",
    text: "Para entender por qué duele físicamente contradecir a siete desconocidos, tenemos que retroceder cien mil años. En la sabana ancestral, contradecir a la tribu podía significar el destierro.",
    hudTag: "MEMORIA EVOLUTIVA · LA TRIBU",
    overlay: null,
    sfx: [],
  },
  {
    id: "63_c4_destierro_muerte",
    chapter: 4,
    stage: "D_ALLY",
    text: "Y el destierro equivalía a morir solo en cuestión de días. Tu cerebro evolucionó bajo una ecuación brutal: equivocarse con el grupo es sobrevivible; tener razón solo puede ser mortal.",
    hudTag: "SUPERVIVENCIA VS VERDAD",
    overlay: null,
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.2, volume: 0.58 }],
  },
  {
    id: "64_c4_hardware_antiguo",
    chapter: 4,
    stage: "E_BRAIN",
    text: "Hoy ya no vivimos en la sabana, pero seguimos cargando exactamente el mismo hardware neuronal dentro del cráneo.",
    hudTag: "HARDWARE ANTIGUO · MUNDO MODERNO",
    overlay: null,
    sfx: [],
  },
  {
    id: "65_c4_transicion_c5",
    chapter: 4,
    stage: "F_MODERN",
    text: "Y aunque ya nadie te siente frente a tarjetas de cartón en 1951, la sala de Solomon Asch nunca cerró sus puertas. Solo cambió de mobiliario.",
    hudTag: "LA SALA SIGUE ABIERTA",
    overlay: null,
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.45 }],
    pauseAfter: 0.65,
  },

  // =========================================================================
  // CAPITULO 5: LA SALA DE ASCH HOY (Y SU VINCULO CON MILGRAM) (66 - 80)
  // =========================================================================
  {
    id: "66_c5_reunion_oficina",
    chapter: 5,
    stage: "F_MODERN",
    text: "Piensa en la última reunión de trabajo donde seis personas asintieron con entusiasmo ante una mala idea o un plazo imposible.",
    hudTag: "CAPÍTULO 05 · LA SALA DE ASCH HOY",
    chapterIntro: true,
    overlay: null,
    sfx: [{ file: "chapter_chime.wav", offsetSec: 0.0, volume: 0.50 }],
  },
  {
    id: "67_c5_silla_7_corporativa",
    chapter: 5,
    stage: "F_MODERN",
    text: "Tú viste el fallo de inmediato. Sabías que la línea B era la correcta. Pero miraste seis rostros asintiendo, sentiste el pinchazo en la amígdala... y preferiste callar.",
    hudTag: "LA SILLA #7 EN LA OFICINA",
    overlay: null,
    sfx: [{ file: "heartbeat.wav", offsetSec: 0.3, volume: 0.45 }],
  },
  {
    id: "68_c5_pensamiento_grupal",
    chapter: 5,
    stage: "F_MODERN",
    text: "En psicología organizacional esto se llama pensamiento grupal. Empresas multimillonarias han quebrado y desastres históricos han ocurrido porque nadie quiso ser el primero en romper la unanimidad.",
    hudTag: "GROUPTHINK · PENSAMIENTO GRUPAL",
    overlay: null,
    sfx: [],
  },
  {
    id: "69_c5_redes_sociales",
    chapter: 5,
    stage: "F_MODERN",
    text: "Ahora mira la pantalla de tu celular. Antes de leer una noticia o evaluar un producto, el algoritmo te muestra cincuenta mil me gusta, reseñas de cinco estrellas y comentarios todos iguales.",
    hudTag: "CÓMPLICES DIGITALES",
    overlay: { type: "stat", value: "50,000 ❤", label: "LOS CONTADORES SOCIALES SON TUS 7 CÓMPLICES HOY", color: "amber" },
    sfx: [{ file: "switch_click.wav", offsetSec: 0.2, volume: 0.48 }],
  },
  {
    id: "70_c5_algoritmo_silla_7",
    chapter: 5,
    stage: "F_MODERN",
    text: "Sin darte cuenta, las redes sociales te sientan cada mañana en la silla número siete: te obligan a escuchar el veredicto de la multitud ANTES de formar el tuyo propio.",
    hudTag: "CONFORMIDAD ALGORÍTMICA",
    overlay: null,
    sfx: [],
  },
  {
    id: "71_c5_burbujas_eco",
    chapter: 5,
    stage: "F_MODERN",
    text: "Y recuerda el número mágico de Asch: bastan tres comentarios seguros en el mismo sentido al principio de un hilo para que miles de lectores repitan la misma postura sin verificar nada.",
    hudTag: "EFECTO CASCADA EN REDES",
    overlay: null,
    sfx: [{ file: "alarm_pulse.wav", offsetSec: 0.25, volume: 0.46 }],
  },
  {
    id: "72_c5_prueba_social_marketing",
    chapter: 5,
    stage: "F_MODERN",
    text: "El marketing moderno lo explota a diario con etiquetas de «el más vendido», colas artificiales y risas grabadas: diseñar consenso visible apaga tu escepticismo en milisegundos.",
    hudTag: "PRUEBA SOCIAL FABRICADA",
    overlay: null,
    sfx: [],
  },
  {
    id: "73_c5_revelacion_milgram",
    chapter: 5,
    stage: "G_ANTIDOTE",
    text: "Y aquí viene una conexión histórica que casi nadie conoce, y que une directamente este Expediente cero dos con nuestro Expediente cero uno.",
    hudTag: "CONEXIÓN SECRETA · EXP. #01 × #02",
    overlay: null,
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.1, volume: 0.65 }],
  },
  {
    id: "74_c5_milgram_alumno_asch",
    chapter: 5,
    stage: "G_ANTIDOTE",
    text: "Stanley Milgram, el famoso creador del experimento de las descargas eléctricas en Yale, fue alumno de doctorado y asistente de investigación del propio Solomon Asch.",
    hudTag: "MAESTRO Y DISCÍPULO",
    overlay: { type: "quote", text: "Stanley Milgram trabajó directamente bajo la mentoría de Solomon Asch antes de diseñar su célebre experimento en Yale (1961).", author: "ARCHIVO HISTÓRICO · HARVARD / PRINCETON" },
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.15, volume: 0.50 }],
  },
  {
    id: "75_c5_pregunta_de_milgram",
    chapter: 5,
    stage: "A_SWARTHMORE",
    text: "Milgram observó las líneas de Asch y se hizo una pregunta mucho más oscura: si la gente cede ante un grupo por una línea inofensiva, ¿qué haría si el grupo o una autoridad le ordenara dañar a otro ser humano?",
    hudTag: "DE LAS LÍNEAS A LOS 450 VOLTIOS",
    overlay: null,
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.45 }],
  },
  {
    id: "76_c5_diferencia_clave",
    chapter: 5,
    stage: "G_ANTIDOTE",
    text: "Juntos dibujan las dos mitades de nuestra vulnerabilidad: Milgram probó cómo la autoridad vertical apaga tu brújula moral; Asch probó cómo la presión horizontal de tus iguales distorsiona tu realidad.",
    hudTag: "AUTORIDAD VERTICAL VS PRESIÓN HORIZONTAL",
    overlay: null,
    sfx: [],
  },
  {
    id: "77_c5_dos_fuerzas_juntas",
    chapter: 5,
    stage: "F_MODERN",
    text: "Cuando ambas fuerzas se combinan en el mundo real —un líder carismático arriba y una mayoría aplaudiendo a los lados—, la independencia individual casi desaparece por completo.",
    hudTag: "LA PINZA PSICOLÓGICA",
    overlay: null,
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.2, volume: 0.60 }],
  },
  {
    id: "78_c5_replicacion_moderna",
    chapter: 5,
    stage: "C_DATA",
    text: "Y si crees que hoy somos más rebeldes que en los años cincuenta, los metaanálisis en más de diecisiete países confirman que aunque el porcentaje varía según la cultura, el mecanismo sigue intacto.",
    hudTag: "METAANÁLISIS EN 17 PAÍSES",
    overlay: null,
    sfx: [],
  },
  {
    id: "79_c5_nadie_inmune",
    chapter: 5,
    stage: "F_MODERN",
    text: "La inteligencia académica tampoco te vacuna. Los sujetos de Swarthmore eran estudiantes brillantes de una universidad de élite, y aun así el setenta y cinco por ciento cayó.",
    hudTag: "EL MITO DE LA INVULNERABILIDAD",
    overlay: null,
    sfx: [],
  },
  {
    id: "80_c5_transicion_antidoto",
    chapter: 5,
    stage: "G_ANTIDOTE",
    text: "Entonces, si tu amígdala y tu corteza visual conspiran para que sigas a la manada, ¿existe una forma práctica de recuperar tu criterio sin aislarte del mundo? Sí. Y está escondida en los propios datos de Asch.",
    hudTag: "CÓMO BLINDAR TU CRITERIO",
    overlay: null,
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.48 }],
    pauseAfter: 0.65,
  },

  // =========================================================================
  // CAPITULO 6: EL ANTIDOTO — COMO ROMPER EL HECHIZO EN 3 SEGUNDOS (81 - 96)
  // =========================================================================
  {
    id: "81_c6_regla_1_titulo",
    chapter: 6,
    stage: "G_ANTIDOTE",
    text: "Herramienta número uno: la regla del anclaje privado de tres segundos. Recuerda qué pasó cuando los participantes escribieron su respuesta en un papel antes de exponerse al grupo.",
    hudTag: "CAPÍTULO 06 · ANTÍDOTO 01 / 03",
    chapterIntro: true,
    overlay: { type: "stat", value: "3 SEGUNDOS", label: "ANCLA TU VEREDICTO EN PRIVADO ANTES DE ESCUCHAR", color: "emerald" },
    sfx: [{ file: "chapter_chime.wav", offsetSec: 0.0, volume: 0.50 }],
  },
  {
    id: "82_c6_regla_1_aplicacion",
    chapter: 6,
    stage: "G_ANTIDOTE",
    text: "Antes de abrir los comentarios de un video polémico o antes de escuchar a seis colegas opinar en una reunión, pregúntate durante tres segundos: «¿Qué pienso yo exactamente sobre esto?» y anótalo.",
    hudTag: "FIJA TU PUNTO DE PARTIDA",
    overlay: null,
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.25, volume: 0.45 }],
  },
  {
    id: "83_c6_regla_1_efecto",
    chapter: 6,
    stage: "G_ANTIDOTE",
    text: "Ese compromiso previo actúa como un ancla cognitiva: impide que la primera ola de opiniones ajenas reescriba tu percepción antes de que siquiera la hayas formulado.",
    hudTag: "ANCLA COGNITIVA ACTIVA",
    overlay: null,
    sfx: [],
  },
  {
    id: "84_c6_regla_2_titulo",
    chapter: 6,
    stage: "E_BRAIN",
    text: "Herramienta número dos: etiqueta la alarma de tu amígdala. Cuando todos coincidan y sientas ese nudo en el estómago al querer discrepar, detente y nómbralo por su nombre real.",
    hudTag: "ANTÍDOTO 02 / 03 · REETIQUETADO",
    overlay: null,
    sfx: [{ file: "switch_click.wav", offsetSec: 0.15, volume: 0.50 }],
  },
  {
    id: "85_c6_regla_2_dialogo",
    chapter: 6,
    stage: "E_BRAIN",
    text: "No significa que estés equivocado. Es solo tu cerebro ancestral sonando una sirena de hace cien mil años por miedo a la expulsión tribal. Separar la emoción del dato te devuelve el control.",
    hudTag: "INCOMODIDAD ≠ ERROR",
    overlay: { type: "quote", text: "«Sentir incomodidad al contradecir a un grupo es una señal evolutiva, no una prueba de que estés equivocado.»", author: "ANTÍDOTO COGNITIVO #02" },
    sfx: [],
  },
  {
    id: "86_c6_regla_3_titulo",
    chapter: 6,
    stage: "D_ALLY",
    text: "Y herramienta número tres, la más poderosa de todas: conviértete en el aliado del cinco punto cinco por ciento.",
    hudTag: "ANTÍDOTO 03 / 03 · EL ALIADO",
    overlay: { type: "stat", value: "5.5%", label: "TU SOLA VOZ LIBERA AL RESTO DE LA SALA", color: "emerald" },
    sfx: [{ file: "shatter_relief.wav", offsetSec: 0.15, volume: 0.62 }],
  },
  {
    id: "87_c6_regla_3_efecto_social",
    chapter: 6,
    stage: "F_MODERN",
    text: "No necesitas gritar ni atacar a nadie. Basta una frase serena y curiosa: «Yo estoy viendo un dato distinto, ¿podemos revisarlo un segundo?». Ese gesto rompe la unanimidad.",
    hudTag: "DISENTIR CON SERENIDAD",
    overlay: null,
    sfx: [],
  },
  {
    id: "88_c6_regla_3_liberar_otros",
    chapter: 6,
    stage: "D_ALLY",
    text: "En el momento en que tú te atreves a ser la primera grieta en el muro, no solo te salvas tú: le das permiso invisible a las otras tres personas de la sala que pensaban igual y callaban por miedo.",
    hudTag: "ROMPER EL MURO DE SILENCIO",
    overlay: null,
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.2, volume: 0.48 }],
  },
  {
    id: "89_c6_regla_lideres",
    chapter: 6,
    stage: "F_MODERN",
    text: "Y si alguna vez lideras un equipo, aplica el truco inverso de Asch: pide las opiniones por escrito antes de debatir en voz alta y habla tú al final, para no convertirte en el primer cómplice.",
    hudTag: "PARA LÍDERES Y EQUIPOS",
    overlay: null,
    sfx: [],
  },
  {
    id: "90_c6_sintesis_visual",
    chapter: 6,
    stage: "B_LINES",
    text: "Al final, el experimento de Solomon Asch en 1951 nunca trató realmente sobre líneas dibujadas en cartón.",
    hudTag: "LA VERDADERA LECCIÓN",
    overlay: null,
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.42 }],
  },
  {
    id: "91_c6_sintesis_espejo",
    chapter: 6,
    stage: "A_SWARTHMORE",
    text: "Trató sobre la frágil frontera entre pertenecer a un grupo y permanecer fiel a la realidad. Sobre lo fácil que es ceder hoy en algo diminuto y acostumbrarse mañana a callar en lo importante.",
    hudTag: "PERTENECER VS VER CLARO",
    overlay: null,
    sfx: [],
  },
  {
    id: "92_c6_pregunta_debate",
    chapter: 6,
    stage: "A_SWARTHMORE",
    text: "Ahora te dejo una pregunta honesta para los comentarios: ¿recuerdas alguna vez en que callaste o asentiste sabiendo perfectamente que la mayoría estaba equivocada? Cuéntalo abajo, te leo.",
    hudTag: "DEBATE EN COMENTARIOS",
    overlay: { type: "quote", text: "¿Alguna vez asentiste ante un grupo sabiendo que estaban equivocados? Cuéntalo abajo 👇", author: "PREGUNTA DEL EXPEDIENTE #02" },
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.2, volume: 0.45 }],
  },
  {
    id: "93_c6_puente_l01",
    chapter: 6,
    stage: "G_ANTIDOTE",
    text: "Si todavía no has visto qué ocurrió cuando el discípulo de Asch, Stanley Milgram, llevó esta idea al extremo con descargas de cuatrocientos cincuenta voltios, te dejo el Expediente cero uno aquí en pantalla.",
    hudTag: "VER EXPEDIENTE #01 · MILGRAM",
    overlay: { type: "stat", value: "EXPEDIENTE #01", label: "EL EXPERIMENTO DE MILGRAM (YALE, 1961)", color: "amber" },
    sfx: [{ file: "switch_click.wav", offsetSec: 0.2, volume: 0.48 }],
  },
  {
    id: "94_c6_teaser_l03",
    chapter: 6,
    stage: "G_ANTIDOTE",
    text: "Y en nuestro próximo expediente vamos a entrar todavía más profundo en tu mente: los siete bugs invisibles de tu cerebro que sabotean tus decisiones todos los días sin que lo notes.",
    hudTag: "PRÓXIMAMENTE · EXPEDIENTE #03",
    overlay: { type: "stat", value: "EXPEDIENTE #03", label: "7 BUGS INVISIBLES DE TU CEREBRO", color: "cyan" },
    sfx: [],
  },
  {
    id: "95_c6_suscripcion",
    chapter: 6,
    stage: "G_ANTIDOTE",
    text: "Suscríbete a PsicoMisterio y activa la campana para no perderte ese expediente. Recuerda: cada vez que entiendes un sesgo, pierde poder sobre ti.",
    hudTag: "PSICOMISTERIO · SUSCRÍBETE",
    overlay: null,
    sfx: [{ file: "chapter_chime.wav", offsetSec: 0.1, volume: 0.50 }],
  },
  {
    id: "96_c6_cierre_final",
    chapter: 6,
    stage: "B_LINES",
    text: "La próxima vez que siete voces te digan que la línea es C... mira una vez más antes de responder.",
    hudTag: "EXPEDIENTE #02 · CERRADO",
    overlay: null,
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.0, volume: 0.60 }],
    pauseAfter: 1.2,
  },
];

// =========================================================================
// UTILIDADES DE AUDIO (FFmpeg via pipe:1 -> fs.writeFileSync)
// =========================================================================
function getAudioDurationSec(filePath) {
  const out = execFileSync(
    "ffprobe",
    ["-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", filePath],
    { encoding: "utf8" },
  );
  return parseFloat(out.trim());
}

function writeWavStereo(outPath, left, right, sr = 44100) {
  fs.mkdirSync(path.dirname(outPath), { recursive: true });
  const numSamples = left.length;
  const dataSize = numSamples * 4;
  const buf = Buffer.alloc(44 + dataSize);
  buf.write("RIFF", 0);
  buf.writeUInt32LE(36 + dataSize, 4);
  buf.write("WAVE", 8);
  buf.write("fmt ", 12);
  buf.writeUInt32LE(16, 16);
  buf.writeUInt16LE(1, 20);
  buf.writeUInt16LE(2, 22);
  buf.writeUInt32LE(sr, 24);
  buf.writeUInt32LE(sr * 4, 28);
  buf.writeUInt16LE(4, 32);
  buf.writeUInt16LE(16, 34);
  buf.write("data", 36);
  buf.writeUInt32LE(dataSize, 40);
  let off = 44;
  for (let i = 0; i < numSamples; i++) {
    const l = Math.max(-1, Math.min(1, left[i]));
    const r = Math.max(-1, Math.min(1, right[i]));
    buf.writeInt16LE(Math.round(l * 32767), off);
    buf.writeInt16LE(Math.round(r * 32767), off + 2);
    off += 4;
  }
  fs.writeFileSync(outPath, buf);
}

function makeRng(seed = 1951) {
  let s = seed >>> 0;
  return () => {
    s = (1664525 * s + 1013904223) >>> 0;
    return (s / 0xffffffff) * 2 - 1;
  };
}

/**
 * BGM Documental Noir Largo (~10 min, 0% copyright) con evolucion armonica suave por capitulos:
 * - Prologo & Cap 1-2: D menor tenso, pulso suave 72 BPM
 * - Cap 3 (Aliado): modulacion sutil mas luminosa (F mayor / D menor abierto)
 * - Cap 4 (Cerebro fMRI): textura electronica clinica con armonico cristalino
 * - Cap 5 (Moderno/Milgram): pulso mas profundo
 * - Cap 6 (Antidoto): resolucion calida en armonicos mayores sutiles
 */
function generateDocumentaryBgm(outPath, durationSec) {
  const SR = 44100;
  const n = Math.ceil(durationSec * SR);
  const L = new Float32Array(n);
  const R = new Float32Array(n);
  const rng = makeRng(1951);
  let lpL = 0;
  let lpR = 0;
  const beatPeriod = 60 / 72;

  for (let i = 0; i < n; i++) {
    const t = i / SR;
    const p = t / durationSec;
    const fadeIn = Math.min(1, t / 2.0);
    const fadeOut = Math.min(1, (durationSec - t) / 3.5);
    const env = Math.max(0, fadeIn * fadeOut);

    const lfo1 = 0.65 + 0.35 * Math.sin(2 * Math.PI * 0.08 * t);
    const lfo2 = 0.55 + 0.45 * Math.sin(2 * Math.PI * 0.045 * t + 1.4);

    // Progresion lenta de raiz (D -> Bb -> C -> A -> D -> F -> D) cada ~32s
    const cycle = Math.floor(t / 32) % 6;
    const rootFreqs = [36.71, 32.70, 43.65, 36.71, 41.20, 36.71];
    const root = rootFreqs[cycle];
    const fifth = root * 1.498 * 2;
    const third = p > 0.80 ? root * 1.26 * 4 : root * 1.189 * 4; // Tercera mayor sutil en capitulo antidoto!

    const sub =
      0.30 * Math.sin(2 * Math.PI * root * t) +
      0.20 * Math.sin(2 * Math.PI * root * 2 * t + 0.25 * Math.sin(2 * Math.PI * 0.14 * t));

    const padL =
      0.13 * lfo1 * Math.sin(2 * Math.PI * fifth * t) +
      0.09 * lfo2 * Math.sin(2 * Math.PI * third * t);
    const padR =
      0.13 * lfo1 * Math.sin(2 * Math.PI * (fifth * 1.003) * t + 0.7) +
      0.09 * lfo2 * Math.sin(2 * Math.PI * (third * 0.997) * t + 1.2);

    const beatPhase = (t % beatPeriod) / beatPeriod;
    const pulseEnv = Math.exp(-beatPhase * 12.0);
    const pulseAmt = p > 0.82 ? 0.09 : 0.14 + 0.06 * Math.sin(Math.PI * p * 3);
    const pulse = pulseAmt * pulseEnv * Math.sin(2 * Math.PI * (root * 1.5) * t);

    // Brillo clinico en seccion fMRI (p entre 0.50 y 0.68)
    const fmriEnv = Math.max(0, Math.sin(Math.PI * Math.max(0, Math.min(1, (p - 0.48) / 0.22))));
    const crystal = 0.032 * fmriEnv * Math.sin(2 * Math.PI * 587.33 * t + 0.8 * Math.sin(2 * Math.PI * 0.3 * t));

    lpL = lpL * 0.988 + rng() * 0.012;
    lpR = lpR * 0.988 + rng() * 0.012;

    L[i] = Math.tanh((sub + padL + pulse + lpL * 0.30 + crystal) * env * 0.80);
    R[i] = Math.tanh((sub + padR + pulse + lpR * 0.30 - crystal * 0.6) * env * 0.80);
  }
  writeWavStereo(outPath, L, R, SR);
}

// SFX extra propios de L-02
function generateCardFlip(outPath) {
  const SR = 44100;
  const n = Math.floor(0.28 * SR);
  const L = new Float32Array(n);
  const R = new Float32Array(n);
  const rng = makeRng(2001);
  let hp = 0;
  let prev = 0;
  for (let i = 0; i < n; i++) {
    const t = i / SR;
    const env = Math.sin(Math.PI * Math.min(1, t / 0.18)) * Math.exp(-t * 14);
    const x = rng();
    hp = 0.85 * (hp + x - prev);
    prev = x;
    const snap = 0.35 * Math.sin(2 * Math.PI * (520 - 240 * t) * t) * Math.exp(-t * 28);
    L[i] = Math.tanh((hp * 0.45 + snap) * env * 1.3);
    R[i] = Math.tanh((hp * 0.42 + snap) * env * 1.25);
  }
  writeWavStereo(outPath, L, R, SR);
}

function generateAlarmPulse(outPath) {
  const SR = 44100;
  const n = Math.floor(0.75 * SR);
  const L = new Float32Array(n);
  const R = new Float32Array(n);
  for (let i = 0; i < n; i++) {
    const t = i / SR;
    const env = Math.min(1, t / 0.04) * Math.exp(-t * 4.2);
    const sig =
      0.42 * Math.sin(2 * Math.PI * 196 * t) +
      0.24 * Math.sin(2 * Math.PI * 207.65 * t) + // disonancia tensa de semitono
      0.18 * Math.sin(2 * Math.PI * 98 * t);
    L[i] = Math.tanh(sig * env * 0.9);
    R[i] = Math.tanh(sig * env * 0.9);
  }
  writeWavStereo(outPath, L, R, SR);
}

function generateShatterRelief(outPath) {
  const SR = 44100;
  const n = Math.floor(1.1 * SR);
  const L = new Float32Array(n);
  const R = new Float32Array(n);
  const rng = makeRng(2005);
  for (let i = 0; i < n; i++) {
    const t = i / SR;
    const chime =
      (0.30 * Math.sin(2 * Math.PI * 523.25 * t) +
        0.24 * Math.sin(2 * Math.PI * 659.25 * t) +
        0.20 * Math.sin(2 * Math.PI * 783.99 * t)) *
      Math.exp(-t * 2.6);
    const sparkle = rng() * 0.25 * Math.exp(-t * 18);
    L[i] = Math.tanh((chime + sparkle) * 0.85);
    R[i] = Math.tanh((chime * 0.96 - sparkle * 0.8) * 0.85);
  }
  writeWavStereo(outPath, L, R, SR);
}

function generateChapterChime(outPath) {
  const SR = 44100;
  const n = Math.floor(1.5 * SR);
  const L = new Float32Array(n);
  const R = new Float32Array(n);
  for (let i = 0; i < n; i++) {
    const t = i / SR;
    const env = Math.min(1, t / 0.03) * Math.exp(-t * 2.1);
    const sig =
      0.34 * Math.sin(2 * Math.PI * 146.83 * t) +
      0.22 * Math.sin(2 * Math.PI * 220.0 * t) +
      0.16 * Math.sin(2 * Math.PI * 440.0 * t) * Math.exp(-t * 1.4);
    L[i] = Math.tanh(sig * env * 0.9);
    R[i] = Math.tanh(sig * env * 0.88);
  }
  writeWavStereo(outPath, L, R, SR);
}

function formatSrtTime(sec) {
  const ms = Math.max(0, Math.round(sec * 1000));
  const h = Math.floor(ms / 3600000);
  const m = Math.floor((ms % 3600000) / 60000);
  const s = Math.floor((ms % 60000) / 1000);
  const rem = ms % 1000;
  const p2 = (v) => String(v).padStart(2, "0");
  const p3 = (v) => String(v).padStart(3, "0");
  return `${p2(h)}:${p2(m)}:${p2(s)},${p3(rem)}`;
}

function buildSrtFromWords(words) {
  const lines = [];
  let idx = 1;
  let chunk = [];
  for (let i = 0; i < words.length; i++) {
    const w = words[i];
    chunk.push(w);
    const textSoFar = chunk.map((c) => c.text).join(" ");
    const nextW = words[i + 1];
    const gapToNext = nextW ? nextW.start - (w.start + w.dur) : 99;
    const endsSentence = /[.!?…]$/.test(w.text);
    const endsClause = /[,;:]$/.test(w.text) && chunk.length >= 5;
    if (chunk.length >= 9 || textSoFar.length >= 46 || endsSentence || endsClause || gapToNext > 0.55 || !nextW) {
      const start = chunk[0].start;
      const end = Math.max(start + 0.4, chunk[chunk.length - 1].start + chunk[chunk.length - 1].dur + 0.08);
      // Dividir en 2 lineas equilibradas si pasa de 36 caracteres
      let formatted = textSoFar;
      if (textSoFar.length > 36 && chunk.length >= 4) {
        const mid = Math.ceil(chunk.length / 2);
        formatted =
          chunk.slice(0, mid).map((c) => c.text).join(" ") +
          "\n" +
          chunk.slice(mid).map((c) => c.text).join(" ");
      }
      lines.push(`${idx}\n${formatSrtTime(start)} --> ${formatSrtTime(end)}\n${formatted}\n`);
      idx++;
      chunk = [];
    }
  }
  return lines.join("\n");
}

function formatYtTimestamp(sec) {
  const s = Math.floor(sec);
  const m = Math.floor(s / 60);
  const rem = s % 60;
  return `${String(m).padStart(2, "0")}:${String(rem).padStart(2, "0")}`;
}

async function main() {
  console.log("=== [L-02] Generando narracion AlvaroNeural (96 planos) + SRT + BGM + SFX ===");

  const beatMeta = [];
  let cursorSec = 0;
  const allWords = [];
  const chapterTimestamps = [];

  for (let i = 0; i < BEATS.length; i++) {
    const b = BEATS[i];
    const mp3Path = path.join(BEATS_DIR, `${b.id}.mp3`);
    const metaJsonPath = path.join(BEATS_DIR, `${b.id}.json`);
    const trimmedWav = path.join(BEATS_DIR, `${b.id}.wav`);

    let words = [];
    if (fs.existsSync(mp3Path) && fs.existsSync(metaJsonPath)) {
      words = JSON.parse(fs.readFileSync(metaJsonPath, "utf8")).words;
    } else {
      const res = synthesizeToDisk({
        text: b.text,
        voice: VOICE,
        rate: RATE,
        pitch: PITCH,
        outMp3Path: mp3Path,
      });
      words = res.words;
      fs.writeFileSync(metaJsonPath, JSON.stringify({ id: b.id, words }, null, 2), "utf8");
    }

    // Recortar silencios muertos inicial/final via FFmpeg -> pipe:1 -> Node fs.writeFileSync
    const pauseAfter = b.pauseAfter ?? 0.22;
    const rawDur = getAudioDurationSec(mp3Path);
    const firstWordStart = words.length > 0 ? Math.max(0, words[0].start - 0.04) : 0;
    const lastWordEnd = words.length > 0 ? Math.min(rawDur, words[words.length - 1].start + words[words.length - 1].dur + 0.12) : rawDur;
    const clipDur = Math.max(1.2, lastWordEnd - firstWordStart);

    const ff = spawnSync(
      "ffmpeg",
      [
        "-y",
        "-hide_banner",
        "-loglevel",
        "error",
        "-i",
        mp3Path,
        "-af",
        `atrim=start=${firstWordStart.toFixed(3)}:end=${(firstWordStart + clipDur).toFixed(3)},asetpts=PTS-STARTPTS,apad=pad_dur=${pauseAfter.toFixed(3)}`,
        "-ar",
        "44100",
        "-ac",
        "2",
        "-f",
        "wav",
        "pipe:1",
      ],
      { maxBuffer: 32 * 1024 * 1024 },
    );
    if (ff.status !== 0) {
      throw new Error(`FFmpeg trim failed on ${b.id}: ${ff.stderr.toString()}`);
    }
    fs.writeFileSync(trimmedWav, ff.stdout);

    const actualDur = getAudioDurationSec(trimmedWav);
    const startSec = Number(cursorSec.toFixed(3));
    const endSec = Number((cursorSec + actualDur).toFixed(3));

    if (i === 0 || b.chapter !== BEATS[i - 1].chapter) {
      const ch = CHAPTERS.find((c) => c.id === b.chapter);
      chapterTimestamps.push({
        id: ch.id,
        code: ch.code,
        title: ch.title,
        accent: ch.accent,
        startSec,
        ytTime: formatYtTimestamp(startSec),
      });
    }

    for (const w of words) {
      const shiftedStart = Math.max(startSec, startSec + (w.start - firstWordStart));
      allWords.push({
        text: w.text,
        start: Number(shiftedStart.toFixed(3)),
        dur: Number(w.dur.toFixed(3)),
        shotId: b.id,
      });
    }

    const remotionStartFrame = Math.round(startSec * 30);
    const remotionEndFrame = Math.round(endSec * 30);
    const remotionDurFrames = Math.max(15, remotionEndFrame - remotionStartFrame);
    const blenderFrames24 = Math.max(24, Math.ceil(actualDur * 24) + 2);

    beatMeta.push({
      id: b.id,
      index: i + 1,
      chapter: b.chapter,
      stage: b.stage,
      chapterIntro: Boolean(b.chapterIntro),
      text: b.text,
      startSec,
      endSec,
      durSec: Number(actualDur.toFixed(3)),
      blenderFrames24,
      remotionStartFrame,
      remotionDurFrames,
      videoStaticPath: `renders/l02/${b.id}.mp4`,
      hudTag: b.hudTag,
      overlay: b.overlay || null,
      sfx: (b.sfx || []).map((s) => ({
        file: `audio/l02/sfx/${s.file}`,
        offsetSec: s.offsetSec,
        volume: s.volume,
      })),
    });

    cursorSec += actualDur;
    if ((i + 1) % 16 === 0 || i === BEATS.length - 1) {
      console.log(`  [${i + 1}/${BEATS.length}] acumulado: ${formatYtTimestamp(cursorSec)} (${cursorSec.toFixed(1)}s)`);
    }
  }

  // Concatenar todos los WAV en narration_master.wav usando concat demuxer -> pipe:1 -> Node
  const concatListPath = path.join(AUDIO_DIR, "_concat_list.txt");
  const concatBody = BEATS.map((b) => `file '${path.join(BEATS_DIR, `${b.id}.wav`).replace(/\\/g, "/")}'`).join("\n");
  fs.writeFileSync(concatListPath, concatBody, "utf8");

  const masterWavPath = path.join(AUDIO_DIR, "narration_master.wav");
  const concatRes = spawnSync(
    "ffmpeg",
    ["-y", "-hide_banner", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", concatListPath, "-ar", "44100", "-ac", "2", "-f", "wav", "pipe:1"],
    { maxBuffer: 256 * 1024 * 1024 },
  );
  if (concatRes.status !== 0) {
    throw new Error(`FFmpeg concat failed: ${concatRes.stderr.toString()}`);
  }
  fs.writeFileSync(masterWavPath, concatRes.stdout);
  fs.unlinkSync(concatListPath);

  const totalDurSec = Number(getAudioDurationSec(masterWavPath).toFixed(3));
  const totalFrames30 = Math.ceil(totalDurSec * 30);
  // Ajustar ultimo shot para cerrar exacto en totalFrames30
  const lastShot = beatMeta[beatMeta.length - 1];
  lastShot.remotionDurFrames = Math.max(15, totalFrames30 - lastShot.remotionStartFrame);

  // Generar BGM Documental Noir 0% copyright
  console.log("  Generando BGM documental Noir 0% copyright...");
  const bgmPath = path.join(AUDIO_DIR, "bgm_l02_noir.wav");
  generateDocumentaryBgm(bgmPath, totalDurSec + 1.0);

  // Generar SFX procedurales
  console.log("  Generando 8 SFX procedurales...");
  generateSubBoom(path.join(SFX_DIR, "sub_boom.wav"));
  generateWhooshDark(path.join(SFX_DIR, "whoosh_dark.wav"));
  generateHeartbeat(path.join(SFX_DIR, "heartbeat.wav"));
  generateDingClinical(path.join(SFX_DIR, "ding_clinical.wav"));
  generateSwitchClick(path.join(SFX_DIR, "switch_click.wav"));
  generateCardFlip(path.join(SFX_DIR, "card_flip.wav"));
  generateAlarmPulse(path.join(SFX_DIR, "alarm_pulse.wav"));
  generateShatterRelief(path.join(SFX_DIR, "shatter_relief.wav"));
  generateChapterChime(path.join(SFX_DIR, "chapter_chime.wav"));

  // Escribir subtitulos_es.srt exactos
  const srtContent = buildSrtFromWords(allWords);
  fs.writeFileSync(SRT_PATH, srtContent, "utf8");

  // Escribir manifiesto JSON
  const manifest = {
    code: "L-02",
    title: "Expediente #02: El Experimento de Asch (1951) — Cómo 7 Extraños Te Hacen Negar Lo Que Ves Con Tus Ojos",
    voice: VOICE,
    fps: 30,
    width: 1920,
    height: 1080,
    totalDurSec,
    totalFrames30,
    totalWords: allWords.length,
    totalBlenderFrames24: beatMeta.reduce((acc, s) => acc + s.blenderFrames24, 0),
    narrationStaticPath: "audio/l02/narration_master.wav",
    bgmStaticPath: "audio/l02/bgm_l02_noir.wav",
    chapters: chapterTimestamps,
    shots: beatMeta,
  };
  fs.writeFileSync(MANIFEST_PATH, JSON.stringify(manifest, null, 2), "utf8");

  console.log("\n=== L-02 AUDIO + SRT + MANIFEST COMPLETADOS ===");
  console.log(`  Duracion total : ${formatYtTimestamp(totalDurSec)} (${totalDurSec}s | ${totalFrames30} frames @ 30fps)`);
  console.log(`  Palabras       : ${allWords.length}`);
  console.log(`  Planos 3D      : ${beatMeta.length} (${manifest.totalBlenderFrames24} frames totales @ 24fps)`);
  console.log(`  SRT YouTube    : ${SRT_PATH}`);
  console.log("  Capitulos YT   :");
  for (const ch of chapterTimestamps) {
    console.log(`    ${ch.ytTime} — ${ch.code}: ${ch.title}`);
  }
}

main().catch((err) => {
  console.error(err);
  process.exit(1);
});
