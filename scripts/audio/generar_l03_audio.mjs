/**
 * generar_l03_audio.mjs — Productor maestro de guion, narracion (AlvaroNeural + WordBoundary),
 * subtitulos SRT exactos para YouTube Studio, BGM documental Noir 0% copyright, SFX
 * y manifiesto sincronizado para L-03:
 * "7 bugs de tu cerebro que sabotean tus decisiones" (Expediente #03 — Sesgos Cognitivos).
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
const AUDIO_DIR = path.join(ROOT, "public", "audio", "l03");
const BEATS_DIR = path.join(AUDIO_DIR, "beats");
const SFX_DIR = path.join(AUDIO_DIR, "sfx");
const MANIFEST_PATH = path.join(ROOT, "src", "largos", "l03", "l03_manifest.json");
const OUT_DIR = path.join(ROOT, "out", "largos", "l03_7_bugs_cerebro");
const SRT_PATH = path.join(OUT_DIR, "subtitulos_es.srt");

fs.mkdirSync(BEATS_DIR, { recursive: true });
fs.mkdirSync(SFX_DIR, { recursive: true });
fs.mkdirSync(path.dirname(MANIFEST_PATH), { recursive: true });
fs.mkdirSync(OUT_DIR, { recursive: true });

const VOICE = "es-ES-AlvaroNeural";
const RATE = "+6%";
const PITCH = "-2Hz";

const CHAPTERS = [
  { id: 0, code: "PRÓLOGO", title: "35,000 Decisiones en Piloto Automático", accent: "amber" },
  { id: 1, code: "BUG #01", title: "Efecto Spotlight: Nadie Te Está Mirando", accent: "cyan" },
  { id: 2, code: "BUG #02", title: "Falacia del Costo Hundido: La Trampa de Invertir de Más", accent: "red" },
  { id: 3, code: "BUG #03", title: "Efecto Dunning-Kruger: La Ilusión de Saberlo Todo", accent: "amber" },
  { id: 4, code: "BUG #04", title: "Sesgo de Confirmación: La Prisión de Tu Propio Ego", accent: "red" },
  { id: 5, code: "BUG #05", title: "Efecto Baader-Meinhof: Cuando Tu Radar Alucina Patrones", accent: "cyan" },
  { id: 6, code: "BUG #06", title: "Aversión a la Pérdida: Por Qué Perder Duele el Doble", accent: "red" },
  { id: 7, code: "BUG #07", title: "Efecto Anclaje: El Primer Número Que Secuestra Tu Mente", accent: "amber" },
  { id: 8, code: "PARCHE MENTAL", title: "Protocolo de 3 Pasos Para Blindar Tus Decisiones", accent: "emerald" },
];

/**
 * 72 planos 3D animados (~9s promedio -> documental completo de ~10:30–11:15 min).
 * stage: A_CORE_BRAIN | B_SPOTLIGHT | C_SUNK_COST | D_DUNNING_CURVE | E_ECHO_CHAMBER | F_RADAR_FREQUENCY | G_SCALE_ANCHOR
 * overlay: stat | quote | mini_test | rule_card | null
 */
const BEATS = [
  // =========================================================================
  // CAPITULO 0: PROLOGO — 35,000 DECISIONES EN PILOTO AUTOMATICO (01 - 06)
  // =========================================================================
  {
    id: "01_hook_35000_decisiones",
    chapter: 0,
    stage: "A_CORE_BRAIN",
    text: "Hoy, antes de irte a dormir, habrás tomado alrededor de treinta y cinco mil decisiones. Y la parte más incómoda es que la enorme mayoría ni siquiera la elegiste tú de forma consciente.",
    hudTag: "EXPEDIENTE #03 · SESGOS COGNITIVOS",
    overlay: { type: "stat", value: "35,000", label: "DECISIONES DIARIAS EN PILOTO AUTOMÁTICO", color: "amber" },
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.0, volume: 0.65 }],
  },
  {
    id: "02_hook_cerebro_ahorro",
    chapter: 0,
    stage: "A_CORE_BRAIN",
    text: "Tu cerebro pesa apenas dos por ciento de tu cuerpo, pero devora el veinte por ciento de toda tu energía. Para no colapsar a mediodía, la evolución le instaló atajos automáticos llamados heurísticos.",
    hudTag: "ARQUITECTURA MENTAL",
    overlay: { type: "stat", value: "20%", label: "DE TU ENERGÍA CONSUME EL CEREBRO", color: "cyan" },
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.44 }],
  },
  {
    id: "03_hook_sistema1_vs_2",
    chapter: 0,
    stage: "A_CORE_BRAIN",
    text: "El premio Nobel Daniel Kahneman lo resumió en dos sistemas: el Sistema Uno, veloz, emocional e impulsivo; y el Sistema Dos, lento, analítico y perezoso.",
    hudTag: "DANIEL KAHNEMAN · PREMIO NOBEL",
    overlay: { type: "rule_card", title: "SISTEMA 1 VS. SISTEMA 2", leftLabel: "SISTEMA 1", leftText: "Rápido · Automático · Vulnerable a bugs", rightLabel: "SISTEMA 2", rightText: "Lento · Analítico · Casi siempre dormido", color: "amber" },
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.2, volume: 0.45 }],
  },
  {
    id: "04_hook_sabana_vs_hoy",
    chapter: 0,
    stage: "A_CORE_BRAIN",
    text: "Esos atajos te salvaban la vida cuando un ruido entre los arbustos podía ser un depredador. Pero en el mundo moderno —con dinero, relaciones, contratos y redes sociales— esos mismos atajos se convierten en bugs silenciosos.",
    hudTag: "CÓDIGO ANTIGUO · MUNDO MODERNO",
    overlay: null,
    sfx: [{ file: "alarm_pulse.wav", offsetSec: 0.35, volume: 0.50 }],
  },
  {
    id: "05_hook_siete_bugs_lista",
    chapter: 0,
    stage: "A_CORE_BRAIN",
    text: "Te hacen callar por vergüenza imaginaria, aguantar años en relaciones o empleos muertos, confiar en incompetentes y pagar de más creyendo que conseguiste una ganga.",
    hudTag: "7 FALLAS SISTÉMICAS",
    overlay: null,
    sfx: [{ file: "heartbeat.wav", offsetSec: 0.2, volume: 0.46 }],
  },
  {
    id: "06_hook_promesa",
    chapter: 0,
    stage: "A_CORE_BRAIN",
    text: "Hoy abrimos el código fuente de tu mente para diseccionar siete bugs invisibles demostrados en laboratorio, y al final te llevarás el protocolo exacto de tres pasos para neutralizarlos.",
    hudTag: "EXPEDIENTE #03 · INICIO",
    overlay: { type: "quote", text: "«No somos seres racionales que a veces sienten; somos seres impulsivos que a veces racionalizan sus propios errores.»", author: "EXPEDIENTE #03 · PSICOMISTERIO" },
    sfx: [{ file: "chapter_chime.wav", offsetSec: 0.0, volume: 0.55 }],
    pauseAfter: 0.65,
  },

  // =========================================================================
  // CAPITULO 1: BUG #01 — EFECTO SPOTLIGHT (07 - 14)
  // =========================================================================
  {
    id: "07_bug1_intro_camiseta",
    chapter: 1,
    chapterIntro: true,
    stage: "B_SPOTLIGHT",
    text: "Bug número uno: el Efecto Spotlight. Imagina entrar tarde a una sala llena de desconocidos llevando puesta una camiseta gigante, chillona y ridícula que jamás elegirías por voluntad propia.",
    hudTag: "BUG #01 · EFECTO SPOTLIGHT",
    overlay: null,
    sfx: [{ file: "chapter_chime.wav", offsetSec: 0.0, volume: 0.55 }],
  },
  {
    id: "08_bug1_gilovich_cornell",
    chapter: 1,
    stage: "B_SPOTLIGHT",
    text: "En el año dos mil, el psicólogo Thomas Gilovich hizo exactamente esa prueba en la Universidad de Cornell. Vistió a estudiantes universitarios con una camiseta enorme del cantante Barry Manilow y los envió a una sala llena de compañeros.",
    hudTag: "CORNELL UNIVERSITY · 2000",
    overlay: { type: "stat", value: "2000", label: "EXPERIMENTO DE THOMAS GILOVICH (CORNELL)", color: "cyan" },
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.42 }],
  },
  {
    id: "09_bug1_prediccion_50",
    chapter: 1,
    stage: "B_SPOTLIGHT",
    text: "Al salir de la habitación, cada participante sentía la piel ardiendo por la vergüenza. Cuando les preguntaron qué porcentaje de la sala había notado la camiseta, su cálculo promedio fue brutal: cerca del cincuenta por ciento.",
    hudTag: "PERCEPCIÓN DE VERGÜENZA",
    overlay: { type: "stat", value: "~50%", label: "CREYERON QUE LOS ESTABAN OBSERVANDO", color: "red" },
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.15, volume: 0.55 }],
  },
  {
    id: "10_bug1_realidad_23",
    chapter: 1,
    stage: "B_SPOTLIGHT",
    text: "Pero al encuestar a las personas que estaban dentro de la sala, la realidad destrozó su ansiedad: apenas el veintitrés por ciento pudo recordar qué tenía la camiseta. Más de tres cuartas partes ni siquiera la registraron.",
    hudTag: "REALIDAD MEDIDA",
    overlay: { type: "stat", value: "23%", label: "REALMENTE NOTÓ LA CAMISETA EN LA SALA", color: "cyan" },
    sfx: [{ file: "shatter_relief.wav", offsetSec: 0.15, volume: 0.55 }],
  },
  {
    id: "11_bug1_por_que_ocurre",
    chapter: 1,
    stage: "B_SPOTLIGHT",
    text: "¿Por qué ocurre este bug? Porque vives atrapado en primera persona. Tu cerebro experimenta tu propio tropiezo, tu mancha en la camisa o tu silencio incómodo con un foco de diez mil vatios encendido encima.",
    hudTag: "EGOCENTRISMO PERCEPTIVO",
    overlay: null,
    sfx: [{ file: "switch_click.wav", offsetSec: 0.2, volume: 0.45 }],
  },
  {
    id: "12_bug1_todos_en_su_foco",
    chapter: 1,
    stage: "B_SPOTLIGHT",
    text: "El detalle que olvidas es que cada persona a tu alrededor tiene exactamente el mismo foco apuntando hacia sí misma. Nadie está auditando tus errores: están demasiado ocupados preocupándose por los suyos.",
    hudTag: "CADA UNO EN SU PROPIO MUNDO",
    overlay: null,
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.25, volume: 0.45 }],
  },
  {
    id: "13_bug1_costo_real",
    chapter: 1,
    stage: "B_SPOTLIGHT",
    text: "Este sesgo te cuesta oportunidades reales todos los días: no haces esa pregunta clave en una junta, no lanzas tu proyecto y no hablas en público por miedo a un juicio masivo que solo existe en tu cabeza.",
    hudTag: "COSTO EN TU VIDA HOY",
    overlay: null,
    sfx: [{ file: "heartbeat.wav", offsetSec: 0.15, volume: 0.42 }],
  },
  {
    id: "14_bug1_cierre_antidoto",
    chapter: 1,
    stage: "B_SPOTLIGHT",
    text: "La regla empírica de Gilovich es liberadora: la próxima vez que sientas que todos notaron tu fallo, divide tu estimado mental entre dos… y aun así seguirás exagerando.",
    hudTag: "ANTÍDOTO BUG #01",
    overlay: { type: "quote", text: "«Te preocuparías mucho menos por lo que otros piensan de ti si descubrieras lo rara vez que lo hacen.»", author: "REGLA DEL EFECTO SPOTLIGHT" },
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.15, volume: 0.44 }],
    pauseAfter: 0.55,
  },

  // =========================================================================
  // CAPITULO 2: BUG #02 — FALACIA DEL COSTO HUNDIDO (15 - 22)
  // =========================================================================
  {
    id: "15_bug2_intro_boleto",
    chapter: 2,
    chapterIntro: true,
    stage: "C_SUNK_COST",
    text: "Bug número dos: la Falacia del Costo Hundido. Haz esta prueba rápida conmigo antes de seguir viendo.",
    hudTag: "BUG #02 · COSTO HUNDIDO",
    overlay: null,
    sfx: [{ file: "chapter_chime.wav", offsetSec: 0.0, volume: 0.55 }],
  },
  {
    id: "16_bug2_experimento_esqui",
    chapter: 2,
    stage: "C_SUNK_COST",
    text: "Imagina que compraste por error dos viajes no reembolsables para el mismo fin de semana: uno de cien dólares a un destino frío que apenas te gusta, y otro de cincuenta dólares a una playa increíble que mueres por visitar.",
    hudTag: "ARKES & BLUMER · 1985",
    overlay: { type: "mini_test", title: "PRUEBA DE ARKES & BLUMER (1985)", optionA: "VIAJE A · $100 (Te gusta poco)", optionB: "VIAJE B · $50 (Te encanta)", foot: "Ninguno es reembolsable. ¿A cuál vas?" },
    sfx: [{ file: "card_flip.wav", offsetSec: 0.1, volume: 0.50 }],
  },
  {
    id: "17_bug2_resultado_54",
    chapter: 2,
    stage: "C_SUNK_COST",
    text: "Los ciento cincuenta dólares ya se perdieron hagas lo que hagas. La única decisión lógica es elegir el viaje donde disfrutarás más. Sin embargo, en el experimento de mil novecientos ochenta y cinco, más de la mitad eligió el viaje peor solo porque costó más caro.",
    hudTag: "LÓGICA VS. EMOCIÓN",
    overlay: { type: "stat", value: "54%", label: "ELIGIÓ EL PEOR VIAJE SOLO PORQUE COSTÓ MÁS", color: "red" },
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.15, volume: 0.60 }],
  },
  {
    id: "18_bug2_efecto_concorde",
    chapter: 2,
    stage: "C_SUNK_COST",
    text: "Este bug es tan destructivo que en economía lleva el nombre de Falacia del Concorde. Los gobiernos de Francia y Reino Unido supieron años antes de terminarlo que el avión supersónico jamás sería rentable… pero siguieron quemando miles de millones para no admitir que lo invertido ya se había perdido.",
    hudTag: "LA FALACIA DEL CONCORDE",
    overlay: null,
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.45 }],
  },
  {
    id: "19_bug2_relaciones_carreras",
    chapter: 2,
    stage: "C_SUNK_COST",
    text: "Y tú haces exactamente lo mismo en tu vida cotidiana. Te quedas tres años extra en una relación rota porque «ya invertiste cinco». Terminas una carrera que detestas porque «ya pasaste la mitad». Ves hasta el final una película aburrida porque «ya pagaste la entrada».",
    hudTag: "POZO SIN FONDO",
    overlay: null,
    sfx: [{ file: "heartbeat.wav", offsetSec: 0.2, volume: 0.48 }],
  },
  {
    id: "20_bug2_mecanismo_dolor",
    chapter: 2,
    stage: "C_SUNK_COST",
    text: "¿Por qué tu cerebro cae tan fácil? Porque cerrar un ciclo te obliga a registrar oficialmente una pérdida. Mientras sigues arrojando tiempo y dinero al pozo, tu mente mantiene viva la ilusión de que «todavía puedes recuperarlo».",
    hudTag: "NEGACIÓN DE LA PÉRDIDA",
    overlay: null,
    sfx: [{ file: "alarm_pulse.wav", offsetSec: 0.2, volume: 0.48 }],
  },
  {
    id: "21_bug2_pasado_irrecuperable",
    chapter: 2,
    stage: "C_SUNK_COST",
    text: "Pero el pasado ya está pagado y no volverá. Seguir pagando hoy por un error de ayer no honra tu inversión anterior: simplemente duplica la factura de tu futuro.",
    hudTag: "VERDAD INCÓMODA",
    overlay: null,
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.12, volume: 0.55 }],
  },
  {
    id: "22_bug2_pregunta_cero",
    chapter: 2,
    stage: "C_SUNK_COST",
    text: "El interruptor para matar este bug cabe en una sola pregunta: si empezaras hoy desde cero, sin haber invertido ni un dólar ni un día, ¿volverías a elegir esto? Si la respuesta es no, ya sabes qué hacer.",
    hudTag: "ANTÍDOTO BUG #02",
    overlay: { type: "quote", text: "«Si empezaras hoy desde cero, ¿volverías a entrar ahí? Si la respuesta es no, estás pagando un costo hundido.»", author: "PRUEBA DEL REEMPLAZO CERO" },
    sfx: [{ file: "shatter_relief.wav", offsetSec: 0.15, volume: 0.50 }],
    pauseAfter: 0.55,
  },

  // =========================================================================
  // CAPITULO 3: BUG #03 — EFECTO DUNNING-KRUGER (23 - 30)
  // =========================================================================
  {
    id: "23_bug3_intro_ladron",
    chapter: 3,
    chapterIntro: true,
    stage: "D_DUNNING_CURVE",
    text: "Bug número tres: el Efecto Dunning-Kruger. En mil novecientos noventa y cinco, un hombre llamado McArthur Wheeler asaltó dos bancos en Pittsburgh a plena luz del día, sin pasamontañas, sonriendo directo a las cámaras de seguridad.",
    hudTag: "BUG #03 · DUNNING-KRUGER",
    overlay: null,
    sfx: [{ file: "chapter_chime.wav", offsetSec: 0.0, volume: 0.55 }],
  },
  {
    id: "24_bug3_jugo_limon",
    chapter: 3,
    stage: "D_DUNNING_CURVE",
    text: "Cuando la policía lo arrestó esa misma noche y le mostró los videos, Wheeler estaba genuinamente en shock. Había frotado jugo de limón en su cara creyendo que, como sirve de tinta invisible en papel, lo volvería invisible ante las cámaras.",
    hudTag: "PITTSBURGH · 1995",
    overlay: null,
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.44 }],
  },
  {
    id: "25_bug3_estudio_1999",
    chapter: 3,
    stage: "D_DUNNING_CURVE",
    text: "Ese caso insólito inspiró a David Dunning y Justin Kruger en mil novecientos noventa y nueve. Evaluaron a cientos de personas en lógica, gramática y humor, y luego les pidieron calificar su propio desempeño.",
    hudTag: "CORNELL · 1999",
    overlay: { type: "stat", value: "12% → 62%", label: "EL CUARTIL MÁS BAJO CREYÓ ESTAR ENCIMA DEL PROMEDIO", color: "amber" },
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.15, volume: 0.58 }],
  },
  {
    id: "26_bug3_doble_carga",
    chapter: 3,
    stage: "D_DUNNING_CURVE",
    text: "El hallazgo fue devastador: quienes obtuvieron el peor puntaje —en el doce por ciento más bajo— estaban convencidos de haber quedado en el sesenta y dos por ciento superior. Dunning lo llamó la doble carga de la incompetencia.",
    hudTag: "LA DOBLE CARGA",
    overlay: null,
    sfx: [{ file: "switch_click.wav", offsetSec: 0.18, volume: 0.46 }],
  },
  {
    id: "27_bug3_pico_estupidez",
    chapter: 3,
    stage: "D_DUNNING_CURVE",
    text: "Las mismas habilidades que necesitas para hacer bien una tarea son exactamente las que necesitas para darte cuenta de que la estás haciendo mal. Cuando sabes muy poco, no ves el tamaño del océano que desconoces, y tu confianza se dispara a la cima.",
    hudTag: "MONTE DE LA CONFIANZA CIEGA",
    overlay: null,
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.2, volume: 0.44 }],
  },
  {
    id: "28_bug3_valle_experto",
    chapter: 3,
    stage: "D_DUNNING_CURVE",
    text: "En el extremo opuesto ocurre la ironía contraria: los verdaderos expertos suelen subestimarse. Como dominan los matices y conocen todo lo que puede fallar, hablan con cautela y dudan… justo lo opuesto al novato ruidoso.",
    hudTag: "PARADOJA DEL EXPERTO",
    overlay: null,
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.40 }],
  },
  {
    id: "29_bug3_trampa_redes",
    chapter: 3,
    stage: "D_DUNNING_CURVE",
    text: "Hoy este bug domina las reuniones de trabajo y las redes sociales: el cerebro confunde seguridad al hablar con competencia real. Por eso seguimos consejos financieros o médicos de personas que leyeron dos artículos ayer.",
    hudTag: "SEGURIDAD ≠ COMPETENCIA",
    overlay: null,
    sfx: [{ file: "alarm_pulse.wav", offsetSec: 0.2, volume: 0.46 }],
  },
  {
    id: "30_bug3_antidoto_humildad",
    chapter: 3,
    stage: "D_DUNNING_CURVE",
    text: "La vacuna contra Dunning-Kruger es doble: desconfía de cualquiera que nunca dice «no lo sé», y cada vez que te sientas cien por ciento seguro en un tema nuevo, pregúntate qué variable clave todavía no estás viendo.",
    hudTag: "ANTÍDOTO BUG #03",
    overlay: { type: "quote", text: "«La ignorancia genera confianza con mucha más frecuencia que el conocimiento.»", author: "CHARLES DARWIN · CITADO POR DUNNING & KRUGER" },
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.15, volume: 0.45 }],
    pauseAfter: 0.55,
  },

  // =========================================================================
  // CAPITULO 4: BUG #04 — SESGO DE CONFIRMACION (31 - 38)
  // =========================================================================
  {
    id: "31_bug4_intro_wason",
    chapter: 4,
    chapterIntro: true,
    stage: "E_ECHO_CHAMBER",
    text: "Bug número cuatro: el Sesgo de Confirmación. Posiblemente el bug más peligroso de toda la psicología humana, porque no actúa como un científico buscando la verdad, sino como un abogado defendiendo a tu ego.",
    hudTag: "BUG #04 · CONFIRMACIÓN",
    overlay: null,
    sfx: [{ file: "chapter_chime.wav", offsetSec: 0.0, volume: 0.55 }],
  },
  {
    id: "32_bug4_prueba_246",
    chapter: 4,
    stage: "E_ECHO_CHAMBER",
    text: "En mil novecientos sesenta, el psicólogo Peter Wason mostró a los participantes la secuencia numérica dos, cuatro, seis y les pidió descubrir la regla secreta proponiendo otras secuencias de tres números.",
    hudTag: "PETER WASON · 1960",
    overlay: { type: "mini_test", title: "ACERTIJO DE WASON (1960)", optionA: "SECUENCIA: 2 — 4 — 6", optionB: "¿Probarías «8-10-12» o «1-5-9»?", foot: "Solo el 20% probó secuencias para refutar su hipótesis." },
    sfx: [{ file: "card_flip.wav", offsetSec: 0.12, volume: 0.48 }],
  },
  {
    id: "33_bug4_resultado_wason",
    chapter: 4,
    stage: "E_ECHO_CHAMBER",
    text: "Casi todos asumieron que la regla era «números pares que suben de dos en dos» y propusieron ocho, diez, doce o veinte, veintidós, veinticuatro. Todos recibieron un sí… y casi todos fallaron. La regla real era simplemente cualquier tres números en orden ascendente.",
    hudTag: "BÚSQUEDA DE CONFIRMACIÓN",
    overlay: { type: "stat", value: "80%", label: "FALLÓ POR BUSCAR SOLO PRUEBAS A FAVOR", color: "red" },
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.15, volume: 0.60 }],
  },
  {
    id: "34_bug4_nadie_refuta",
    chapter: 4,
    stage: "E_ECHO_CHAMBER",
    text: "Nadie intentó proponer una secuencia que contradijera su teoría, como uno, dos, tres o siete, cinco, dos. Nuestro cerebro odia la incomodidad de estar equivocado, así que diseña pruebas amañadas para darse siempre la razón.",
    hudTag: "PRUEBAS AMAÑADAS",
    overlay: null,
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.42 }],
  },
  {
    id: "35_bug4_camara_eco",
    chapter: 4,
    stage: "E_ECHO_CHAMBER",
    text: "Este bug se multiplica por diez en internet. Los algoritmos de redes sociales aprendieron qué te indigna y qué valida tus creencias, encerrándote dentro de una cámara de espejos donde todo parece confirmar tu postura.",
    hudTag: "CÁMARA DE ECO DIGITAL",
    overlay: null,
    sfx: [{ file: "heartbeat.wav", offsetSec: 0.2, volume: 0.46 }],
  },
  {
    id: "36_bug4_interpretacion_sesgada",
    chapter: 4,
    stage: "E_ECHO_CHAMBER",
    text: "Y lo más perturbador es que dos personas con creencias opuestas pueden leer exactamente el mismo estudio científico y salir aún más convencidas de su postura original: cada una recuerda los datos a favor y descarta el resto como «sesgado».",
    hudTag: "FILTRO SELECTIVO",
    overlay: null,
    sfx: [{ file: "alarm_pulse.wav", offsetSec: 0.2, volume: 0.45 }],
  },
  {
    id: "37_bug4_impacto_decisiones",
    chapter: 4,
    stage: "E_ECHO_CHAMBER",
    text: "Cuando te enamoras de una inversión, una pareja o una idea de negocio, este sesgo borra las banderas rojas frente a tus narices y amplifica cualquier excusa pequeña que justifique seguir adelante.",
    hudTag: "CEGUERA ANTE BANDERAS ROJAS",
    overlay: null,
    sfx: [{ file: "switch_click.wav", offsetSec: 0.18, volume: 0.45 }],
  },
  {
    id: "38_bug4_antidoto_refutar",
    chapter: 4,
    stage: "E_ECHO_CHAMBER",
    text: "Para desactivarlo, invierte la búsqueda antes de decidir algo importante: en lugar de buscar tres razones por las que tienes razón, oblígate a encontrar los dos mejores argumentos que demostrarían que estás equivocado.",
    hudTag: "ANTÍDOTO BUG #04",
    overlay: { type: "quote", text: "«Si nunca buscas pruebas en contra de tus propias ideas, no estás pensando: estás defendiendo una ilusión.»", author: "PRINCIPIO DE FALSACIÓN · WASON" },
    sfx: [{ file: "shatter_relief.wav", offsetSec: 0.15, volume: 0.48 }],
    pauseAfter: 0.55,
  },

  // =========================================================================
  // CAPITULO 5: BUG #05 — EFECTO BAADER-MEINHOF (39 - 46)
  // =========================================================================
  {
    id: "39_bug5_intro_auto_rojo",
    chapter: 5,
    chapterIntro: true,
    stage: "F_RADAR_FREQUENCY",
    text: "Bug número cinco: el Efecto Baader-Meinhof, conocido en ciencia como la Ilusión de Frecuencia. Seguro te ha pasado esto: decides comprar un modelo específico de auto o escuchas una palabra rara por primera vez…",
    hudTag: "BUG #05 · BAADER-MEINHOF",
    overlay: null,
    sfx: [{ file: "chapter_chime.wav", offsetSec: 0.0, volume: 0.55 }],
  },
  {
    id: "40_bug5_aparece_todos_lados",
    chapter: 5,
    stage: "F_RADAR_FREQUENCY",
    text: "Y de repente, esa misma semana, ves ese mismo auto en cada semáforo y lees esa palabra tres veces seguidas en distintos lugares. Tu intuición te susurra que el universo te está mandando una señal.",
    hudTag: "ILUSIÓN DE FRECUENCIA",
    overlay: null,
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.44 }],
  },
  {
    id: "41_bug5_sar_filtro",
    chapter: 5,
    stage: "F_RADAR_FREQUENCY",
    text: "El universo no cambió ni una sola pieza. Lo que cambió fue un filtro neurológico en tu tronco cerebral llamado Sistema de Activación Reticular. Cada segundo recibes millones de estímulos visuales y tu cerebro borra más del noventa y nueve por ciento.",
    hudTag: "SISTEMA DE ACTIVACIÓN RETICULAR",
    overlay: { type: "stat", value: "99%+", label: "DE LOS ESTÍMULOS SON FILTRADOS EN SILENCIO", color: "cyan" },
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.2, volume: 0.46 }],
  },
  {
    id: "42_bug5_etiqueta_prioritaria",
    chapter: 5,
    stage: "F_RADAR_FREQUENCY",
    text: "En el instante en que algo entra en tu foco emocional o de interés, tu cerebro le coloca una etiqueta prioritaria. Esos autos siempre estuvieron circulando por tu ciudad; simplemente ahora tu radar dejó de ignorarlos.",
    hudTag: "RADAR SELECTIVO",
    overlay: null,
    sfx: [{ file: "switch_click.wav", offsetSec: 0.16, volume: 0.46 }],
  },
  {
    id: "43_bug5_peligro_tendencias",
    chapter: 5,
    stage: "F_RADAR_FREQUENCY",
    text: "¿Por qué este fenómeno aparentemente inofensivo arruina decisiones? Porque te hace creer que una moda pasajera, un síntoma médico o una inversión de alto riesgo «está creciendo explosivamente en todas partes».",
    hudTag: "FALSAS TENDENCIAS",
    overlay: null,
    sfx: [{ file: "alarm_pulse.wav", offsetSec: 0.25, volume: 0.48 }],
  },
  {
    id: "44_bug5_paranoia_ansiedad",
    chapter: 5,
    stage: "F_RADAR_FREQUENCY",
    text: "También alimenta la ansiedad y la hipocondría: lees sobre una enfermedad rara o una crisis económica, y al día siguiente tu radar empieza a cazar cualquier titular o molestia menor como prueba de peligro inminente.",
    hudTag: "AMPLIFICACIÓN DE MIEDO",
    overlay: null,
    sfx: [{ file: "heartbeat.wav", offsetSec: 0.18, volume: 0.46 }],
  },
  {
    id: "45_bug5_origen_nombre",
    chapter: 5,
    stage: "F_RADAR_FREQUENCY",
    text: "Curiosamente, el nombre nació en mil novecientos noventa y cuatro cuando un lector de periódico en Minnesota notó que tras escuchar por primera vez sobre el grupo Baader-Meinhof, volvió a oírlo dos veces en veinticuatro horas.",
    hudTag: "MINNESOTA · 1994",
    overlay: null,
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.38 }],
  },
  {
    id: "46_bug5_antidoto_datos",
    chapter: 5,
    stage: "F_RADAR_FREQUENCY",
    text: "El remedio es simple: antes de asumir que «ahora todo el mundo hace esto», consulta la tasa base real con números fríos. Que tu radar lo detecte hoy no significa que ayer no existiera.",
    hudTag: "ANTÍDOTO BUG #05",
    overlay: { type: "quote", text: "«Que tu atención recién haya encendido el radar no significa que la realidad acaba de cambiar.»", author: "REGLA DE LA TASA BASE" },
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.15, volume: 0.45 }],
    pauseAfter: 0.55,
  },

  // =========================================================================
  // CAPITULO 6: BUG #06 — AVERSION A LA PERDIDA (47 - 54)
  // =========================================================================
  {
    id: "47_bug6_intro_moneda",
    chapter: 6,
    chapterIntro: true,
    stage: "G_SCALE_ANCHOR",
    text: "Bug número seis: la Aversión a la Pérdida. Supón que lanzamos una moneda limpia al aire. Si sale cara, pierdes cien dólares. ¿Cuánto tendrías que ganar si sale cruz para aceptar la apuesta?",
    hudTag: "BUG #06 · AVERSIÓN A LA PÉRDIDA",
    overlay: { type: "mini_test", title: "APUESTA DE KAHNEMAN & TVERSKY", optionA: "CARA → Pierdes $100", optionB: "CRUZ → ¿Cuánto exiges ganar?", foot: "La mayoría rechaza ganar $150; exige al menos $200." },
    sfx: [{ file: "chapter_chime.wav", offsetSec: 0.0, volume: 0.55 }],
  },
  {
    id: "48_bug6_ratio_2a1",
    chapter: 6,
    stage: "G_SCALE_ANCHOR",
    text: "En los estudios de Daniel Kahneman y Amos Tversky de mil novecientos setenta y nueve, casi nadie aceptaba ganar ciento veinte ni ciento cincuenta dólares. La mayoría exigía ganar al menos doscientos para compensar el riesgo de perder cien.",
    hudTag: "TEORÍA DE LAS PERSPECTIVAS · 1979",
    overlay: { type: "stat", value: "2 : 1", label: "PERDER DUELE EL DOBLE DE LO QUE ALEGRA GANAR", color: "red" },
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.15, volume: 0.62 }],
  },
  {
    id: "49_bug6_cerebro_supervivencia",
    chapter: 6,
    stage: "G_SCALE_ANCHOR",
    text: "Psicológicamente, perder algo duele aproximadamente el doble de lo que satisface ganar exactamente lo mismo. En la prehistoria tenía sentido: ganar comida extra te daba comodidad, pero perder tus reservas significaba morir.",
    hudTag: "ASIMETRÍA EVOLUTIVA",
    overlay: null,
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.42 }],
  },
  {
    id: "50_bug6_efecto_dotacion",
    chapter: 6,
    stage: "G_SCALE_ANCHOR",
    text: "Ese desequilibrio dispara también el Efecto Dotación: en el instante en que posees una taza, una casa o un puesto de trabajo, tu cerebro le infla el valor solo porque ahora siente pánico a perderlo.",
    hudTag: "EFECTO DOTACIÓN",
    overlay: null,
    sfx: [{ file: "switch_click.wav", offsetSec: 0.18, volume: 0.45 }],
  },
  {
    id: "51_bug6_marketing_escasez",
    chapter: 6,
    stage: "G_SCALE_ANCHOR",
    text: "El marketing moderno explota este bug con precisión quirúrgica. «Prueba gratis por treinta días» no busca que descubras un producto: busca que lo sientas tuyo para que cancelarlo te duela como una pérdida.",
    hudTag: "TRAMPA DE PRUEBA GRATIS",
    overlay: null,
    sfx: [{ file: "alarm_pulse.wav", offsetSec: 0.22, volume: 0.48 }],
  },
  {
    id: "52_bug6_paralisis_cambio",
    chapter: 6,
    stage: "G_SCALE_ANCHOR",
    text: "Y en tus decisiones vitales te paraliza: prefieres un empleo mediocre pero seguro antes que arriesgarte a uno brillante, porque el cerebro exagera el dolor de lo que podrías perder e ignora el costo silencioso de quedarte quieto.",
    hudTag: "SESGO DEL STATU QUO",
    overlay: null,
    sfx: [{ file: "heartbeat.wav", offsetSec: 0.18, volume: 0.46 }],
  },
  {
    id: "53_bug6_no_decidir_cuesta",
    chapter: 6,
    stage: "G_SCALE_ANCHOR",
    text: "El problema es que no cambiar también es una pérdida: pierdes años, crecimiento y oportunidades que nunca entran en tu balanza emocional porque son invisibles.",
    hudTag: "COSTO DE OPORTUNIDAD",
    overlay: null,
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.40 }],
  },
  {
    id: "54_bug6_antidoto_reencuadre",
    chapter: 6,
    stage: "G_SCALE_ANCHOR",
    text: "Para equilibrar la balanza, reencuadra la decisión en sentido inverso: en vez de preguntarte qué puedes perder si actúas, escribe en una hoja exactamente qué vas a perder si dentro de tres años sigues en el mismo lugar.",
    hudTag: "ANTÍDOTO BUG #06",
    overlay: { type: "quote", text: "«No actuar también tiene un precio; simplemente se cobra en cuotas silenciosas de tiempo.»", author: "REENCUADRE DE PÉRDIDA" },
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.15, volume: 0.44 }],
    pauseAfter: 0.55,
  },

  // =========================================================================
  // CAPITULO 7: BUG #07 — EFECTO ANCLAJE (55 - 62)
  // =========================================================================
  {
    id: "55_bug7_intro_ruleta",
    chapter: 7,
    chapterIntro: true,
    stage: "G_SCALE_ANCHOR",
    text: "Bug número siete: el Efecto Anclaje. En mil novecientos setenta y cuatro, Tversky y Kahneman hicieron girar una ruleta trucada frente a voluntarios que solo se detenía en dos números: el diez o el sesenta y cinco.",
    hudTag: "BUG #07 · EFECTO ANCLAJE",
    overlay: null,
    sfx: [{ file: "chapter_chime.wav", offsetSec: 0.0, volume: 0.55 }],
  },
  {
    id: "56_bug7_onu_africa",
    chapter: 7,
    stage: "G_SCALE_ANCHOR",
    text: "Justo después de ver el número al azar, les preguntaron qué porcentaje de países de la ONU pertenecían a África. Un número salido de una ruleta no tiene relación alguna con geografía… pero secuestró sus respuestas.",
    hudTag: "RULETA TRUCADA · 1974",
    overlay: { type: "stat", value: "25% vs 45%", label: "ESTIMACIONES SEGÚN EL NÚMERO DE LA RULETA (10 vs 65)", color: "amber" },
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.15, volume: 0.60 }],
  },
  {
    id: "57_bug7_ancla_azar",
    chapter: 7,
    stage: "G_SCALE_ANCHOR",
    text: "Quienes vieron el diez calcularon en promedio un veinticinco por ciento. Quienes vieron el sesenta y cinco saltaron hasta un cuarenta y cinco por ciento. Incluso un número completamente absurdo funciona como un ancla magnética para el cerebro.",
    hudTag: "MAGNETISMO NUMÉRICO",
    overlay: null,
    sfx: [{ file: "switch_click.wav", offsetSec: 0.18, volume: 0.46 }],
  },
  {
    id: "58_bug7_precios_tachados",
    chapter: 7,
    stage: "G_SCALE_ANCHOR",
    text: "Una vez que entiendes este bug, empiezas a verlo en todas partes. Ese precio tachado de doscientos dólares al lado de «hoy por noventa y nueve» no te informa un descuento real: clava un ancla en doscientos para que noventa y nueve parezca barato.",
    hudTag: "ANCLAS EN PRECIOS",
    overlay: null,
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.42 }],
  },
  {
    id: "59_bug7_plato_caro_menu",
    chapter: 7,
    stage: "G_SCALE_ANCHOR",
    text: "En los restaurantes de lujo, el plato exageradamente caro en la esquina del menú casi nunca está ahí para venderse: su verdadero trabajo es hacer que el segundo plato más caro te parezca una elección razonable.",
    hudTag: "PSICOLOGÍA DE MENÚS",
    overlay: null,
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.2, volume: 0.44 }],
  },
  {
    id: "60_bug7_negociacion_sueldo",
    chapter: 7,
    stage: "G_SCALE_ANCHOR",
    text: "Y en negociaciones salariales o compra de autos, quien lanza la primera cifra controla todo el rango de la conversación. Incluso si sabes que el número es exagerado, tu cerebro ajusta a partir de él… y casi siempre ajusta demasiado poco.",
    hudTag: "NEGOCIACIONES REALES",
    overlay: null,
    sfx: [{ file: "alarm_pulse.wav", offsetSec: 0.2, volume: 0.46 }],
  },
  {
    id: "61_bug7_jueces_dados",
    chapter: 7,
    stage: "G_SCALE_ANCHOR",
    text: "El dato más inquietante llegó en un estudio con jueces profesionales en Alemania: después de lanzar dados trucados antes de dictar una sentencia hipotética, los jueces que sacaron números altos impusieron condenas meses más largas.",
    hudTag: "ESTUDIO EN JUECES · ALEMANIA",
    overlay: null,
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.14, volume: 0.56 }],
  },
  {
    id: "62_bug7_antidoto_ancla",
    chapter: 7,
    stage: "G_SCALE_ANCHOR",
    text: "La defensa contra el anclaje es implacable: antes de mirar precios tachados o escuchar una oferta, define tu propio valor objetivo en un papel. Y si alguien lanza un ancla absurda, descártala explícitamente y reinicia el cálculo desde cero.",
    hudTag: "ANTÍDOTO BUG #07",
    overlay: { type: "quote", text: "«Quien fija la primera cifra en una mesa fija las paredes invisibles de tu negociación.»", author: "REGLA DEL CONTRA-ANCLAJE" },
    sfx: [{ file: "shatter_relief.wav", offsetSec: 0.15, volume: 0.48 }],
    pauseAfter: 0.55,
  },

  // =========================================================================
  // CAPITULO 8: PARCHE MENTAL — PROTOCOLO DE 3 PASOS + PUENTE A L-04 (63 - 72)
  // =========================================================================
  {
    id: "63_antidoto_verdad_neuro",
    chapter: 8,
    chapterIntro: true,
    stage: "A_CORE_BRAIN",
    text: "Ahora viene la pregunta definitiva: si estos siete bugs están cableados en tu biología, ¿puedes borrarlos para siempre? La respuesta honesta de la neurociencia es no. Ni siquiera Daniel Kahneman, después de cincuenta años estudiándolos, dejó de caer en ellos.",
    hudTag: "PARCHE MENTAL · REALIDAD",
    overlay: null,
    sfx: [{ file: "chapter_chime.wav", offsetSec: 0.0, volume: 0.55 }],
  },
  {
    id: "64_antidoto_sistema_externo",
    chapter: 8,
    stage: "A_CORE_BRAIN",
    text: "Pero los pilotos de avión tampoco confían en su memoria perfecta: usan listas de verificación. Para blindar tus decisiones importantes no necesitas un cerebro sobrehumano; necesitas un protocolo de diez segundos que despierte al Sistema Dos.",
    hudTag: "DESPERTAR AL SISTEMA 2",
    overlay: null,
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.42 }],
  },
  {
    id: "65_antidoto_regla_1",
    chapter: 8,
    stage: "A_CORE_BRAIN",
    text: "Paso uno: la Regla del Cero. Ante cualquier relación, compra o proyecto que te consume, borra el pasado de la ecuación y pregúntate: si hoy no hubiera invertido nada, ¿elegiría entrar? Eso desactiva el Costo Hundido y la Aversión a la Pérdida.",
    hudTag: "PASO 01 · REGLA DEL CERO",
    overlay: { type: "rule_card", title: "PASO 01 · REGLA DEL CERO", leftLabel: "NEUTRALIZA", leftText: "Costo Hundido y Aversión a la Pérdida", rightLabel: "PREGUNTA CLAVE", rightText: "«Si empezara hoy desde cero, ¿lo elegiría?»", color: "emerald" },
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.16, volume: 0.48 }],
  },
  {
    id: "66_antidoto_regla_2",
    chapter: 8,
    stage: "A_CORE_BRAIN",
    text: "Paso dos: el Abogado del Diablo. Antes de firmar, discutir o invertir, escribe dos argumentos sólidos por los que podrías estar completamente equivocado y verifica los datos base. Eso rompe Dunning-Kruger, Confirmación y Baader-Meinhof.",
    hudTag: "PASO 02 · ABOGADO DEL DIABLO",
    overlay: { type: "rule_card", title: "PASO 02 · ABOGADO DEL DIABLO", leftLabel: "NEUTRALIZA", leftText: "Confirmación, Dunning-Kruger y Radar", rightLabel: "ACCIÓN CLAVE", rightText: "Escribe 2 pruebas en contra antes de decidir", color: "cyan" },
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.16, volume: 0.48 }],
  },
  {
    id: "67_antidoto_regla_3",
    chapter: 8,
    stage: "A_CORE_BRAIN",
    text: "Paso tres: la Pausa 10-10-10 con ancla propia. Fija tu cifra o criterio antes de entrar a la sala, y pregúntate cómo importará esta decisión en diez minutos, diez meses y diez años. En segundos, el Efecto Spotlight y el Anclaje pierden su poder.",
    hudTag: "PASO 03 · PAUSA 10-10-10",
    overlay: { type: "rule_card", title: "PASO 03 · PAUSA 10-10-10", leftLabel: "NEUTRALIZA", leftText: "Efecto Spotlight y Anclaje", rightLabel: "HORIZONTE", rightText: "10 minutos · 10 meses · 10 años", color: "amber" },
    sfx: [{ file: "shatter_relief.wav", offsetSec: 0.15, volume: 0.52 }],
  },
  {
    id: "68_antidoto_resumen_7",
    chapter: 8,
    stage: "A_CORE_BRAIN",
    text: "Recuerda los siete nombres para detectarlos en vivo: Spotlight, Costo Hundido, Dunning-Kruger, Confirmación, Baader-Meinhof, Aversión a la Pérdida y Anclaje. Cuando sabes nombrar el truco, el truco deja de controlarte.",
    hudTag: "MAPA DE LOS 7 BUGS",
    overlay: null,
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.42 }],
  },
  {
    id: "69_cierre_pregunta_comunidad",
    chapter: 8,
    stage: "A_CORE_BRAIN",
    text: "Ahora dime con total sinceridad en los comentarios: de estos siete bugs mentales, ¿cuál es el que más te ha costado dinero, tiempo o paz mental en tu vida? Te leo abajo.",
    hudTag: "DEBATE EN COMENTARIOS",
    overlay: { type: "quote", text: "💬 ¿Cuál de estos 7 bugs te ha hecho perder más tiempo, dinero o paz? Cuéntalo abajo 👇", author: "COMUNIDAD PSICOMISTERIO" },
    sfx: [{ file: "ding_clinical.wav", offsetSec: 0.18, volume: 0.44 }],
  },
  {
    id: "70_cierre_conectar_l02",
    chapter: 8,
    stage: "A_CORE_BRAIN",
    text: "Y si todavía no has visto cómo siete desconocidos pueden hackear tu percepción en segundos, te dejo en pantalla el Expediente cero dos sobre el Experimento de Asch, que complementa directamente lo que acabas de descubrir.",
    hudTag: "EXPEDIENTE RELACIONADO #02",
    overlay: null,
    sfx: [{ file: "whoosh_dark.wav", offsetSec: 0.0, volume: 0.40 }],
  },
  {
    id: "71_cierre_teaser_l04",
    chapter: 8,
    stage: "A_CORE_BRAIN",
    text: "En nuestro próximo expediente bajaremos todavía más profundo en la neurología humana: la Parálisis del Sueño y por qué personas de culturas completamente distintas ven la misma sombra oscura a las tres de la madrugada.",
    hudTag: "PRÓXIMAMENTE · EXPEDIENTE #04",
    overlay: { type: "stat", value: "3:00 AM", label: "PRÓXIMO EXPEDIENTE #04 · PARÁLISIS DEL SUEÑO", color: "red" },
    sfx: [{ file: "sub_boom.wav", offsetSec: 0.14, volume: 0.58 }],
  },
  {
    id: "72_cierre_outro",
    chapter: 8,
    stage: "A_CORE_BRAIN",
    text: "Suscríbete a PsicoMisterio, activa la campanita y nunca vuelvas a confiar ciegamente en tu piloto automático. Nos vemos en el próximo expediente.",
    hudTag: "PSICOMISTERIO · ARCHIVO CERRADO",
    overlay: null,
    sfx: [{ file: "chapter_chime.wav", offsetSec: 0.1, volume: 0.55 }],
    pauseAfter: 1.0,
  },
];

// =========================================================================
// SINTESIS DE AUDIO PROCEDURAL (BGM DOCUMENTAL 0% COPYRIGHT + SFX EXTRA)
// =========================================================================
function getAudioDurationSec(filePath) {
  const out = execFileSync(
    "ffprobe",
    ["-v", "error", "-show_entries", "format=duration", "-of", "default=noprint_wrappers=1:nokey=1", filePath],
    { encoding: "utf8" },
  ).trim();
  return parseFloat(out);
}

function writeWavStereo(outPath, left, right, sr = 44100) {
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

function makeRng(seed = 2027) {
  let s = seed >>> 0;
  return () => {
    s = (1664525 * s + 1013904223) >>> 0;
    return (s / 0xffffffff) * 2 - 1;
  };
}

function generateDocumentaryBgm(outPath, durationSec) {
  const SR = 44100;
  const n = Math.ceil(durationSec * SR);
  const L = new Float32Array(n);
  const R = new Float32Array(n);
  const rng = makeRng(2027);
  let lpL = 0;
  let lpR = 0;
  const beatPeriod = 60 / 74;

  for (let i = 0; i < n; i++) {
    const t = i / SR;
    const p = t / durationSec;
    const fadeIn = Math.min(1, t / 2.0);
    const fadeOut = Math.min(1, (durationSec - t) / 3.5);
    const env = Math.max(0, fadeIn * fadeOut);

    const lfo1 = 0.65 + 0.35 * Math.sin(2 * Math.PI * 0.075 * t);
    const lfo2 = 0.55 + 0.45 * Math.sin(2 * Math.PI * 0.042 * t + 1.2);

    // Progresion Noir C menor -> Ab -> Bb -> G -> C menor -> Eb (resolucion luminosa en capitulo Parche Mental)
    const cycle = Math.floor(t / 30) % 6;
    const rootFreqs = [32.70, 25.96, 29.14, 24.50, 32.70, 38.89];
    const root = rootFreqs[cycle];
    const fifth = root * 1.498 * 2;
    const third = p > 0.85 ? root * 1.26 * 4 : root * 1.189 * 4;

    const sub =
      0.30 * Math.sin(2 * Math.PI * root * t) +
      0.20 * Math.sin(2 * Math.PI * root * 2 * t + 0.22 * Math.sin(2 * Math.PI * 0.13 * t));

    const padL =
      0.13 * lfo1 * Math.sin(2 * Math.PI * fifth * t) +
      0.09 * lfo2 * Math.sin(2 * Math.PI * third * t);
    const padR =
      0.13 * lfo1 * Math.sin(2 * Math.PI * (fifth * 1.003) * t + 0.7) +
      0.09 * lfo2 * Math.sin(2 * Math.PI * (third * 0.997) * t + 1.2);

    const beatPhase = (t % beatPeriod) / beatPeriod;
    const pulseEnv = Math.exp(-beatPhase * 12.0);
    const pulseAmt = p > 0.86 ? 0.09 : 0.13 + 0.05 * Math.sin(Math.PI * p * 4);
    const pulse = pulseAmt * pulseEnv * Math.sin(2 * Math.PI * (root * 1.5) * t);

    // Textura electronica sutil en seccion radar / sesgos medios
    const techEnv = Math.max(0, Math.sin(Math.PI * Math.max(0, Math.min(1, (p - 0.45) / 0.28))));
    const crystal = 0.028 * techEnv * Math.sin(2 * Math.PI * 523.25 * t + 0.7 * Math.sin(2 * Math.PI * 0.28 * t));

    lpL = lpL * 0.988 + rng() * 0.012;
    lpR = lpR * 0.988 + rng() * 0.012;

    L[i] = Math.tanh((sub + padL + pulse + lpL * 0.28 + crystal) * env * 0.80);
    R[i] = Math.tanh((sub + padR + pulse + lpR * 0.28 - crystal * 0.6) * env * 0.80);
  }
  writeWavStereo(outPath, L, R, SR);
}

function generateCardFlip(outPath) {
  const SR = 44100;
  const n = Math.floor(0.28 * SR);
  const L = new Float32Array(n);
  const R = new Float32Array(n);
  const rng = makeRng(3001);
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
      0.24 * Math.sin(2 * Math.PI * 207.65 * t) +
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
  const rng = makeRng(3005);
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
      0.34 * Math.sin(2 * Math.PI * 130.81 * t) +
      0.22 * Math.sin(2 * Math.PI * 196.0 * t) +
      0.16 * Math.sin(2 * Math.PI * 392.0 * t) * Math.exp(-t * 1.4);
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
  console.log(`=== [L-03] Generando narracion AlvaroNeural (${BEATS.length} planos) + SRT + BGM + SFX ===`);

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
      const cached = JSON.parse(fs.readFileSync(metaJsonPath, "utf8"));
      if (cached.text === b.text) {
        words = cached.words;
      }
    }
    if (words.length === 0) {
      const res = synthesizeToDisk({
        text: b.text,
        voice: VOICE,
        rate: RATE,
        pitch: PITCH,
        outMp3Path: mp3Path,
      });
      words = res.words;
      fs.writeFileSync(metaJsonPath, JSON.stringify({ id: b.id, text: b.text, words }, null, 2), "utf8");
    }

    const pauseAfter = b.pauseAfter ?? 0.22;
    const rawDur = getAudioDurationSec(mp3Path);
    const firstWordStart = words.length > 0 ? Math.max(0, words[0].start - 0.04) : 0;
    const lastWordEnd = words.length > 0 ? Math.min(rawDur, words[words.length - 1].start + words[words.length - 1].dur + 0.12) : rawDur;
    const clipDur = Math.max(1.2, lastWordEnd - firstWordStart);

    const ff = spawnSync(
      "ffmpeg",
      [
        "-y", "-hide_banner", "-loglevel", "error",
        "-i", mp3Path,
        "-af", `atrim=start=${firstWordStart.toFixed(3)}:end=${(firstWordStart + clipDur).toFixed(3)},asetpts=PTS-STARTPTS,apad=pad_dur=${pauseAfter.toFixed(3)}`,
        "-ar", "44100", "-ac", "2", "-f", "wav", "pipe:1",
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
      videoStaticPath: `renders/l03/${b.id}.mp4`,
      hudTag: b.hudTag,
      overlay: b.overlay || null,
      sfx: (b.sfx || []).map((s) => ({
        file: `audio/l03/sfx/${s.file}`,
        offsetSec: s.offsetSec,
        volume: s.volume,
      })),
    });

    cursorSec += actualDur;
    if ((i + 1) % 12 === 0 || i === BEATS.length - 1) {
      console.log(`  [${i + 1}/${BEATS.length}] acumulado: ${formatYtTimestamp(cursorSec)} (${cursorSec.toFixed(1)}s)`);
    }
  }

  const concatListPath = path.join(AUDIO_DIR, "_concat_list.txt");
  const concatBody = BEATS.map((b) => `file '${path.join(BEATS_DIR, `${b.id}.wav`).replace(/\\/g, "/")}'`).join("\n");
  fs.writeFileSync(concatListPath, concatBody, "utf8");

  const masterWavPath = path.join(AUDIO_DIR, "narration_master.wav");
  const concatRes = spawnSync(
    "ffmpeg",
    ["-y", "-hide_banner", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", concatListPath, "-af", "highpass=f=75,acompressor=threshold=-16dB:ratio=2.5:attack=8:release=120,loudnorm=I=-15:TP=-1.5:LRA=7", "-ar", "44100", "-ac", "2", "-f", "wav", "pipe:1"],
    { maxBuffer: 256 * 1024 * 1024 },
  );
  if (concatRes.status !== 0) {
    throw new Error(`FFmpeg concat failed: ${concatRes.stderr.toString()}`);
  }
  fs.writeFileSync(masterWavPath, concatRes.stdout);
  fs.unlinkSync(concatListPath);

  const totalDurSec = Number(getAudioDurationSec(masterWavPath).toFixed(3));
  const totalFrames30 = Math.ceil(totalDurSec * 30);
  const lastShot = beatMeta[beatMeta.length - 1];
  lastShot.remotionDurFrames = Math.max(15, totalFrames30 - lastShot.remotionStartFrame);

  console.log("  Generando BGM documental Noir 0% copyright...");
  const bgmPath = path.join(AUDIO_DIR, "bgm_l03_noir.wav");
  generateDocumentaryBgm(bgmPath, totalDurSec + 1.0);

  console.log("  Generando 9 SFX procedurales...");
  generateSubBoom(path.join(SFX_DIR, "sub_boom.wav"));
  generateWhooshDark(path.join(SFX_DIR, "whoosh_dark.wav"));
  generateHeartbeat(path.join(SFX_DIR, "heartbeat.wav"));
  generateDingClinical(path.join(SFX_DIR, "ding_clinical.wav"));
  generateSwitchClick(path.join(SFX_DIR, "switch_click.wav"));
  generateCardFlip(path.join(SFX_DIR, "card_flip.wav"));
  generateAlarmPulse(path.join(SFX_DIR, "alarm_pulse.wav"));
  generateShatterRelief(path.join(SFX_DIR, "shatter_relief.wav"));
  generateChapterChime(path.join(SFX_DIR, "chapter_chime.wav"));

  const srtContent = buildSrtFromWords(allWords);
  fs.writeFileSync(SRT_PATH, srtContent, "utf8");

  const manifest = {
    code: "L-03",
    title: "7 bugs de tu cerebro que sabotean tus decisiones",
    voice: VOICE,
    fps: 30,
    width: 1920,
    height: 1080,
    totalDurSec,
    totalFrames30,
    totalWords: allWords.length,
    totalBlenderFrames24: beatMeta.reduce((acc, s) => acc + s.blenderFrames24, 0),
    narrationStaticPath: "audio/l03/narration_master.wav",
    bgmStaticPath: "audio/l03/bgm_l03_noir.wav",
    chapters: chapterTimestamps,
    shots: beatMeta,
  };
  fs.writeFileSync(MANIFEST_PATH, JSON.stringify(manifest, null, 2), "utf8");

  console.log("\n=== L-03 AUDIO + SRT + MANIFEST COMPLETADOS ===");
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
