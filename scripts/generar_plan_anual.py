# -*- coding: utf-8 -*-
"""
Generador del Plan Anual V2 (Dic 2026 - Dic 2027) para PsicoMisterio.
Genera:
  1) out/canal/estrategia_y_plan_anual_2026_2027.md
  2) out/canal/plan_anual_2026_2027.csv (UTF-8 con BOM para Excel / Google Sheets)

Estrategia V2: Video Largo PRIMERO -> Shorts DESPUES (conectados desde segundo 1)
+ Reutilizacion en Facebook Reels + Placas 4:5 + Carruseles semanales.
"""

import csv
import os
from datetime import date, timedelta

OUT_DIR = r"C:\laragon\www\PSICOMISTERIO\out\canal"
os.makedirs(OUT_DIR, exist_ok=True)

DIAS_ES = {
    0: "Lunes",
    1: "Martes",
    2: "Miércoles",
    3: "Jueves",
    4: "Viernes",
    5: "Sábado",
    6: "Domingo",
}

MESES_ES = {
    1: "Ene", 2: "Feb", 3: "Mar", 4: "Abr", 5: "May", 6: "Jun",
    7: "Jul", 8: "Ago", 9: "Sep", 10: "Oct", 11: "Nov", 12: "Dic",
}

# Cada bloque tiene:
# - code: L-01 .. L-32
# - pilar: uno de los 7 pilares
# - title: Titulo del Video Largo
# - estado_largo: estado inicial
# - shorts: lista de titulos de Shorts (todos conectados a este Largo desde segundo 1)
# - fb_posts: lista de placas/carruseles de Facebook asociados al bloque
BLOQUES = [
    {
        "code": "L-01",
        "pilar": "1. Experimentos Clásicos",
        "title": "Expediente #01: El Experimento de Milgram — Por Qué el 65% Obedeció Hasta el Final (Yale, 1961)",
        "estado": "PUBLICADO (IMPULSAR AHORA)",
        "fecha_largo": date(2026, 12, 9),
        "shorts": [
            "40 psiquiatras apostaron menos del 1%… pero el 65% apretó la descarga máxima",
            "Las 4 frases exactas con las que un desconocido te hace obedecer sin amenazas",
            "Estado Agéntico: el interruptor de piloto automático que apaga tu culpa",
            "La trampa del compromiso escalonado: por qué nadie empieza en 450 voltios",
            "El truco de la bata blanca que duplicó la obediencia (y sigue activo hoy)",
        ],
        "fb_posts": [
            ("Placa 4:5 (Debate)", "65% llegó hasta la descarga máxima en Yale solo por una bata blanca. ¿En qué voltio dirías BASTA tú?"),
            ("Carrusel 4:5 (5 láminas)", "Los 4 mecanismos psicológicos de Milgram que hoy moldean tu obediencia en el trabajo"),
            ("Placa 4:5 (Dato Shock)", "40 psiquiatras juraron que menos del 1% llegaría al final. Fallaron por 64 puntos porcentuales"),
        ],
    },
    {
        "code": "L-02",
        "pilar": "1. Experimentos Clásicos",
        "title": "Expediente #02: El Experimento de Asch (1951) — Cómo 7 Extraños Te Hacen Negar Lo Que Ves Con Tus Ojos (10 min)",
        "estado": "PRÓXIMO ANCLA (PROMETIDO EN L-01)",
        "shorts": [
            "Cómo 7 actores hicieron que gente inteligente negara la longitud obvia de una línea",
            "El número mágico de personas que necesita un grupo para doblegar tu criterio",
            "Por qué UN solo aliado rompe casi por completo la presión social (Asch 1951)",
            "Influencia normativa vs. informativa: ¿dudas de tus ojos o solo temes quedar mal?",
            "El truco de 3 segundos para no caer en la presión de grupo en reuniones reales",
        ],
        "fb_posts": [
            ("Placa 4:5 (Test Visual)", "Test de Asch: si 7 personas en una sala juran que la línea A mide igual que la C, ¿callarías o discutirías?"),
            ("Carrusel 4:5 (6 láminas)", "5 señales de que estás cediendo a la conformidad social sin darte cuenta"),
        ],
    },
    {
        "code": "L-03",
        "pilar": "3. Sesgos Cognitivos",
        "title": "Expediente #03: 7 Bugs Invisibles de tu Cerebro Que Te Hacen Tomar Malas Decisiones Todos los Días (11 min)",
        "estado": "POR PRODUCIR",
        "shorts": [
            "Efecto Spotlight: por qué crees que todos notan tus errores (cuando nadie mira)",
            "Falacia del costo hundido: por qué sigues en relaciones o proyectos que ya murieron",
            "Efecto Dunning-Kruger: por qué quien menos sabe suele hablar con más seguridad",
            "Sesgo de confirmación: cómo tu cerebro borra pruebas que contradicen tu ego",
            "Efecto Baader-Meinhof: por qué compras un auto y de pronto lo ves en todas partes",
        ],
        "fb_posts": [
            ("Placa 4:5 (Debate)", "Falacia del costo hundido: ¿cuánto tiempo aguantaste algo solo porque ya habías invertido demasiado?"),
            ("Carrusel 4:5 (7 láminas)", "7 sesgos cognitivos que manipulan tus decisiones diarias (y cómo detectarlos)"),
        ],
    },
    {
        "code": "L-04",
        "pilar": "5. Sueños, Memoria y Neurología",
        "title": "Expediente #04: Parálisis del Sueño — Por Qué Humanos de Todo el Mundo Ven la Misma Sombra a las 3 AM (10 min)",
        "estado": "POR PRODUCIR",
        "shorts": [
            "Qué ocurre exactamente en tu cerebro cuando despiertas pero tu cuerpo no responde",
            "Por qué sientes una presencia oscura en el pecho durante la parálisis del sueño",
            "El origen científico de las antiguas leyendas de demonios nocturnos",
            "3 detonantes ocultos que disparan episodios de parálisis del sueño esta semana",
            "Qué hacer en los primeros 5 segundos si despiertas paralizado esta noche",
        ],
        "fb_posts": [
            ("Placa 4:5 (Pregunta Viral)", "¿Alguna vez despertaste sin poder mover un dedo ni gritar? Cuenta qué sentiste en ese instante"),
            ("Carrusel 4:5 (5 láminas)", "Lo que realmente pasa en tu cerebro durante una parálisis del sueño (explicado en 3D)"),
        ],
    },
    {
        "code": "L-05",
        "pilar": "2. Psicología Oscura y Persuasión",
        "title": "Expediente #05: 6 Técnicas de Manipulación Silenciosa Que Usan Contigo Sin Que Lo Notes (11 min)",
        "estado": "POR PRODUCIR",
        "shorts": [
            "Refuerzo intermitente: por qué el trato frío y caliente engancha más que el cariño constante",
            "Gaslighting silencioso: las 3 frases cotidianas que hacen dudar de tu propia memoria",
            "Técnica del pie en la puerta: cómo un favor diminuto te hace aceptar uno enorme",
            "Efecto Ben Franklin: por qué pedir un favor hace que alguien te estime más",
            "La técnica del 'puerta en la cara' que usan vendedores y jefes cada semana",
        ],
        "fb_posts": [
            ("Placa 4:5 (Alerta)", "El refuerzo intermitente activa el mismo circuito cerebral que una máquina tragamonedas"),
            ("Carrusel 4:5 (6 láminas)", "6 tácticas de manipulación cotidiana y la frase exacta para neutralizar cada una"),
        ],
    },
    {
        "code": "L-06",
        "pilar": "4. Relaciones y Conducta Social",
        "title": "Expediente #06: Los 4 Estilos de Apego — Por Qué Siempre Repites el Mismo Patrón en tus Relaciones (12 min)",
        "estado": "POR PRODUCIR",
        "shorts": [
            "La trampa ansioso-evitativo: por qué persigues a quien más se aleja de ti",
            "Apego evitativo: por qué algunas personas se enfrían justo cuando todo va bien",
            "Cómo un experimento con niños de 12 meses predijo relaciones adultas 20 años después",
            "Apego desorganizado: querer cercanía y tenerle terror al mismo tiempo",
            "3 señales claras de que estás frente a una persona con apego seguro",
        ],
        "fb_posts": [
            ("Placa 4:5 (Debate)", "Ansioso, evitativo, desorganizado o seguro: ¿qué patrón notas más en tus relaciones pasadas?"),
            ("Carrusel 4:5 (6 láminas)", "Guía visual de los 4 estilos de apego en menos de 1 minuto"),
        ],
    },
    {
        "code": "L-07",
        "pilar": "6. Dinero, Dopamina y Hábitos",
        "title": "Expediente #07: Secuestro Dopaminérgico — Cómo tu Celular y los Precios Hackean tu Cerebro en 3 Segundos (11 min)",
        "estado": "POR PRODUCIR",
        "shorts": [
            "Por qué $9.99 sigue engañando a tu cerebro aunque sepas perfectamente que es un truco",
            "El diseño de tragamonedas escondido detrás del gesto de deslizar hacia abajo",
            "Efecto Anclaje: por qué el plato más caro del menú existe solo para venderte el segundo",
            "Por qué procrastinas de verdad (la neurociencia confirma que NO es pereza)",
            "Efecto IKEA: por qué valoras más algo cuando tú mismo armaste una parte",
        ],
        "fb_posts": [
            ("Placa 4:5 (Dato Shock)", "Tu cerebro no libera dopamina cuando obtienes el premio, sino en la incertidumbre de si llegará"),
            ("Carrusel 4:5 (5 láminas)", "5 trucos psicológicos de precios y apps diseñados para vaciar tu atención y tu bolsillo"),
        ],
    },
    {
        "code": "L-08",
        "pilar": "7. Casos Reales e Histeria Colectiva",
        "title": "Expediente #08: Casos Reales Donde el Cerebro Rompió Toda Lógica (Phineas Gage, H.M. y Tanganica) (12 min)",
        "estado": "POR PRODUCIR",
        "shorts": [
            "Phineas Gage: la barra de hierro que le cambió la personalidad en un segundo",
            "El Paciente H.M.: vivió 55 años atrapado en los últimos 30 segundos",
            "La epidemia de la risa de 1962 que obligó a cerrar 14 escuelas por meses",
            "La verdadera historia detrás del Síndrome de Estocolmo (no fue lo que te contaron)",
            "Por qué un rumor sin pruebas puede provocar síntomas físicos reales en una multitud",
        ],
        "fb_posts": [
            ("Placa 4:5 (Misterio Real)", "En 1962 una risa contagiosa paralizó pueblos enteros durante meses. Así funciona la histeria colectiva"),
            ("Carrusel 4:5 (5 láminas)", "4 casos médicos reales que revelaron cómo se construye tu identidad"),
        ],
    },
    {
        "code": "L-09",
        "pilar": "1. Experimentos Clásicos",
        "title": "Expediente #09: El Efecto Espectador — Por Qué Cuanta Más Gente Hay, Menos Probabilidad Tienes de Recibir Ayuda (10 min)",
        "estado": "POR PRODUCIR",
        "shorts": [
            "El experimento de la sala llena de humo: por qué nadie salió corriendo",
            "Difusión de responsabilidad: el pensamiento exacto que paraliza a una multitud",
            "La frase exacta que debes gritar en una emergencia para que SÍ te ayuden",
            "Ignorancia pluralista: fingir calma mientras todos entran en pánico por dentro",
            "El mito vs. la verdad real del caso Kitty Genovese de 1964",
        ],
        "fb_posts": [
            ("Placa 4:5 (Utilidad Viral)", "En una emergencia nunca grites '¡Ayuda!'. Señala a UNA persona concreta y dale una orden directa"),
            ("Carrusel 4:5 (5 láminas)", "Por qué las multitudes se congelan ante una crisis (Efecto Espectador)"),
        ],
    },
    {
        "code": "L-10",
        "pilar": "5. Sueños, Memoria y Neurología",
        "title": "Expediente #10: Tu Memoria Te Miente — Falsos Recuerdos, Efecto Mandela y el Experimento de Elizabeth Loftus (11 min)",
        "estado": "POR PRODUCIR",
        "shorts": [
            "Cómo psicólogos implantaron el recuerdo falso de perderse en un centro comercial",
            "Cada vez que recuerdas algo, tu cerebro lo edita sin avisarte",
            "Por qué el Efecto Mandela ocurre en millones de cerebros al mismo tiempo",
            "Un solo verbo cambió la velocidad que recordaban los testigos de un choque",
            "Por qué las memorias más vívidas pueden estar tan equivocadas como las borrosas",
        ],
        "fb_posts": [
            ("Placa 4:5 (Test Memoria)", "El hombre del Monopoly: ¿lleva monóculo o nunca tuvo uno? Tu cerebro te está jugando una broma"),
            ("Carrusel 4:5 (5 láminas)", "Por qué los testigos presenciales fallan más de lo que imaginas"),
        ],
    },
    {
        "code": "L-11",
        "pilar": "2. Psicología Oscura y Persuasión",
        "title": "Expediente #11: Cómo las Sectas y Estafadores Reclutan Personas Inteligentes (El Protocolo BITE) (12 min)",
        "estado": "POR PRODUCIR",
        "shorts": [
            "El mayor mito sobre las sectas: NO buscan gente ingenua, buscan personas en transición",
            "Love Bombing: el abrazo perfecto que desactiva tu pensamiento crítico en 48 horas",
            "Aislamiento progresivo: cómo te separan de tu entorno sin prohibirte nada",
            "Por qué admitir que fuiste estafado duele más que perder el dinero",
            "Las 4 alertas rojas de un grupo de alto control (Modelo BITE)",
        ],
        "fb_posts": [
            ("Placa 4:5 (Debate)", "Nadie cree que caería en una estafa o secta... y exactamente esa confianza es la puerta de entrada"),
            ("Carrusel 4:5 (6 láminas)", "Las 4 fases psicológicas de reclutamiento en grupos coercitivos"),
        ],
    },
    {
        "code": "L-12",
        "pilar": "4. Relaciones y Conducta Social",
        "title": "Expediente #12: Psicología de la Primera Impresión — Lo Que tu Cerebro Decide en 100 Milisegundos (10 min)",
        "estado": "POR PRODUCIR",
        "shorts": [
            "Efecto Halo: cómo un solo rasgo positivo distorsiona todo lo que piensas de alguien",
            "Efecto Pratfall: por qué cometer un pequeño error te hace caer MEJOR",
            "El silencio de 4 segundos que obliga a la otra persona a decir la verdad",
            "Efecto Camaleón: por qué imitamos gestos de quien nos agrada sin notarlo",
            "El error de lenguaje corporal que proyecta inseguridad antes de abrir la boca",
        ],
        "fb_posts": [
            ("Placa 4:5 (Dato Social)", "Tu cerebro juzga confiabilidad y competencia en 100 milisegundos, antes de escuchar una palabra"),
            ("Carrusel 4:5 (5 láminas)", "5 efectos psicológicos invisibles que definen cualquier primera impresión"),
        ],
    },
    {
        "code": "L-13",
        "pilar": "1. Experimentos Clásicos",
        "title": "Expediente #13: La Prisión de Stanford (1971) — Qué Fue Real y Qué Ocultó Philip Zimbardo Durante 40 Años (12 min)",
        "estado": "POR PRODUCIR",
        "shorts": [
            "El experimento que iba a durar 14 días y tuvo que cancelarse al día 6",
            "Las grabaciones secretas que revelaron que los guardias fueron instruidos a ser duros",
            "Efecto Lucifer: cuando el uniforme y el rol devoran tu identidad personal",
            "El estudiante que fingió un colapso mental solo para poder salir a estudiar",
            "La lección real de Stanford que sigue vigente (más allá del mito)",
        ],
        "fb_posts": [
            ("Placa 4:5 (Revelación)", "Durante décadas nos contaron la Prisión de Stanford incompleta: las cintas ocultas cambiaron la historia"),
            ("Carrusel 4:5 (5 láminas)", "Prisión de Stanford: 3 cosas que fueron reales y 2 que fueron guionadas"),
        ],
    },
    {
        "code": "L-14",
        "pilar": "5. Sueños, Memoria y Neurología",
        "title": "Expediente #14: Síndromes Neurológicos Tan Extraños Que Parecen Ciencia Ficción (Capgras, Cotard y Mano Ajena) (12 min)",
        "estado": "POR PRODUCIR",
        "shorts": [
            "Síndrome de Capgras: cuando ves a tu madre pero tu cerebro jura que es una impostora",
            "Síndrome de la mano ajena: cuando tu propia mano actúa con voluntad independiente",
            "Prosopagnosia: vivir en un mundo donde todos los rostros se borran al instante",
            "Síndrome de Alicia en el País de las Maravillas: ver tu habitación encogerse",
            "Por qué estos síndromes demuestran que tu 'yo' es un equipo de módulos cerebrales",
        ],
        "fb_posts": [
            ("Placa 4:5 (Asombro)", "En el Síndrome de Capgras reconoces la cara exacta de un ser querido, pero falta la chispa emocional"),
            ("Carrusel 4:5 (5 láminas)", "5 síndromes cerebrales reales que prueban cuán frágil es nuestra percepción"),
        ],
    },
    {
        "code": "L-15",
        "pilar": "3. Sesgos Cognitivos",
        "title": "Expediente #15: Por Qué Más Opciones Te Hacen Más Infeliz — Paradoja de la Elección y Fatiga Mental (10 min)",
        "estado": "POR PRODUCIR",
        "shorts": [
            "El experimento de las 24 mermeladas vs. 6: por qué elegir entre menos vendió 10 veces más",
            "Fatiga de decisiones: por qué los jueces son más estrictos justo antes del almuerzo",
            "Por qué pasas 40 minutos eligiendo película en streaming y terminas sin ver nada",
            "Maximizadores vs. Satisfactores: el rasgo que predice si te arrepientes tras decidir",
            "La regla de las 3 opciones para eliminar el bloqueo mental en 1 minuto",
        ],
        "fb_posts": [
            ("Placa 4:5 (Cotidiano)", "24 sabores atrajeron miradas, pero 6 sabores vendieron 10 veces más. ¿Te paraliza elegir?"),
            ("Carrusel 4:5 (5 láminas)", "Cómo vencer la fatiga de decisiones antes de mediodía"),
        ],
    },
    {
        "code": "L-16",
        "pilar": "6. Dinero, Dopamina y Hábitos",
        "title": "Expediente #16: Psicología del Burnout Silencioso — Por Qué Estás Agotado Incluso Después de Descansar (11 min)",
        "estado": "POR PRODUCIR",
        "shorts": [
            "Efecto Zeigarnik: por qué las tareas sin terminar te roban energía a las 2 AM",
            "Descanso pasivo vs. descanso mental: por qué mirar el celular te cansa más",
            "La señal silenciosa #1 de que tu cerebro entró en fatiga crónica",
            "Por qué tu mente confunde un correo del trabajo con un depredador real",
            "El ritual de cierre de 2 minutos que apaga el bucle del Efecto Zeigarnik",
        ],
        "fb_posts": [
            ("Placa 4:5 (Identificación)", "Dormiste 8 horas y sigues agotado: probablemente sufres carga mental por Efecto Zeigarnik"),
            ("Carrusel 4:5 (5 láminas)", "5 diferencias entre estar cansado y tener el sistema nervioso saturado"),
        ],
    },
    {
        "code": "L-17",
        "pilar": "1. Experimentos Clásicos",
        "title": "Expediente #17: El Experimento del Malvavisco — La Verdad Oculta Detrás del Autocontrol Infantil (10 min)",
        "estado": "POR PRODUCIR",
        "shorts": [
            "Un malvavisco ahora o dos en 15 minutos: qué hicieron realmente los niños en Stanford",
            "El giro de 2018 que cambió la famosa conclusión del Experimento del Malvavisco",
            "Por qué la confianza en los adultos pesa más que la fuerza de voluntad",
            "El truco mental de los niños que SÍ lograron esperar sin mirar el dulce",
            "Cómo aplicar 'enfriar el estímulo' cuando quieres romper un mal hábito hoy",
        ],
        "fb_posts": [
            ("Placa 4:5 (Mito vs Realidad)", "El test del malvavisco no medía solo fuerza de voluntad: medía si el niño confiaba en que cumplirían su promesa"),
            ("Carrusel 4:5 (5 láminas)", "Lo que de verdad funciona para tener autocontrol sin depender de motivación"),
        ],
    },
    {
        "code": "L-18",
        "pilar": "2. Psicología Oscura y Persuasión",
        "title": "Expediente #18: Psicología de la Mentira — Por Qué Casi Todos Fallan al Detectar un Mentiroso (11 min)",
        "estado": "POR PRODUCIR",
        "shorts": [
            "El mito más repetido de TikTok: desviar la mirada NO significa que alguien mienta",
            "Por qué las personas lanzando una moneda aciertan casi igual que los humanos detectando mentiras",
            "Carga cognitiva: por qué pedir contar una historia al revés delata mentiras reales",
            "Efecto Pinocho térmico: el microcambio real en la nariz al mentir bajo presión",
            "El sesgo de verdad: por qué evolucionamos para creer primero y dudar después",
        ],
        "fb_posts": [
            ("Placa 4:5 (Mito Roto)", "Mirar hacia arriba a la izquierda NO prueba una mentira. La ciencia desmontó ese mito hace años"),
            ("Carrusel 4:5 (5 láminas)", "3 mitos falsos vs. 3 señales reales de sobrecarga cognitiva al mentir"),
        ],
    },
    {
        "code": "L-19",
        "pilar": "5. Sueños, Memoria y Neurología",
        "title": "Expediente #19: El Misterio del Déjà Vu, los Sueños Lúcidos y Por Qué Olvidas el 90% al Despertar (11 min)",
        "estado": "POR PRODUCIR",
        "shorts": [
            "Déjà vu: el fallo de verificación de memoria que confirma que tu cerebro SÍ funciona bien",
            "Jamais vu: el fenómeno opuesto donde una palabra común te parece totalmente extraña",
            "Por qué tu cerebro borra casi todos tus sueños en los primeros 5 minutos",
            "Qué pasa en tu corteza prefrontal cuando te das cuenta de que estás soñando",
            "Por qué nunca puedes leer un reloj o texto estable dentro de un sueño",
        ],
        "fb_posts": [
            ("Placa 4:5 (Curiosidad)", "Repite una palabra común 30 veces seguidas: sentirás 'Jamais Vu', lo opuesto exacto al Déjà Vu"),
            ("Carrusel 4:5 (5 láminas)", "5 misterios nocturnos de tu cerebro explicados por la neurociencia"),
        ],
    },
    {
        "code": "L-20",
        "pilar": "4. Relaciones y Conducta Social",
        "title": "Expediente #20: Por Qué Nos Atrae Quien Nos Ignora — Psicología del Deseo, Escasez y Rechazo (11 min)",
        "estado": "POR PRODUCIR",
        "shorts": [
            "Reactancia psicológica: por qué prohibirte algo lo vuelve inmediatamente más deseable",
            "Por qué la incertidumbre dispara más obsesión que el interés claro",
            "El dolor del rechazo social enciende las mismas zonas cerebrales que el dolor físico",
            "Efecto Romeo y Julieta: cuando la oposición externa intensifica una relación",
            "Cómo distinguir química real de simple ansiedad por incertidumbre",
        ],
        "fb_posts": [
            ("Placa 4:5 (Reflexión)", "Muchas veces no es 'química intensa': es tu cerebro confundiendo ansiedad por incertidumbre con enamoramiento"),
            ("Carrusel 4:5 (5 láminas)", "Química real vs. enganche por incertidumbre: 5 señales claras"),
        ],
    },
    {
        "code": "L-21",
        "pilar": "3. Sesgos Cognitivos",
        "title": "Expediente #21: La Ilusión de Control — Por Qué Creemos Dominar el Azar (Apuestas, Supersticiones y Riesgo) (11 min)",
        "estado": "POR PRODUCIR",
        "shorts": [
            "Por qué soplas los dados o aprietas más fuerte el botón aunque no cambie nada",
            "Falacia del apostador: por qué 10 rojos seguidos NO hacen más probable el negro",
            "Efecto casi-acierto: cómo los casinos convierten una pérdida en ganas de seguir",
            "Las palomas supersticiosas de B.F. Skinner (y por qué hacemos exactamente lo mismo)",
            "Sesgo del superviviente: los aviones con agujeros de bala que enseñaron a pensar mejor",
        ],
        "fb_posts": [
            ("Placa 4:5 (Clásico Visual)", "Los puntos rojos en este avión de 1943 casi hacen reforzar las zonas equivocadas. Así engaña el sesgo del superviviente"),
            ("Carrusel 4:5 (5 láminas)", "5 ilusiones mentales que explican por qué confiamos mal en la suerte"),
        ],
    },
    {
        "code": "L-22",
        "pilar": "7. Casos Reales e Histeria Colectiva",
        "title": "Expediente #22: El Experimento de la Cueva de los Ladrones — Cómo Crear Enemigos Mortales en 5 Días (11 min)",
        "estado": "POR PRODUCIR",
        "shorts": [
            "22 niños normales divididos en dos campamentos: en 5 días se odiaban a muerte",
            "Sesgo endogrupal: basta lanzar una moneda para favorecer a tu bando",
            "Por qué juntar a dos grupos rivales en una cena solo empeoró el conflicto",
            "El único método que logró convertir enemigos en amigos en 48 horas (metas supraordenadas)",
            "Cómo usan exactamente este mecanismo las redes sociales para polarizarte hoy",
        ],
        "fb_posts": [
            ("Placa 4:5 (Social)", "En 1954 bastaron 5 días para volver enemigos a dos grupos idénticos. Hoy el algoritmo lo hace en 5 minutos"),
            ("Carrusel 4:5 (5 láminas)", "Cómo nace el 'nosotros contra ellos' en tu cerebro (Robbers Cave, 1954)"),
        ],
    },
    {
        "code": "L-23",
        "pilar": "6. Dinero, Dopamina y Hábitos",
        "title": "Expediente #23: Por Qué Odiamos Perder el Doble de Lo Que Amamos Ganar — Kahneman y Tversky (11 min)",
        "estado": "POR PRODUCIR",
        "shorts": [
            "Aversión a la pérdida: perder $100 duele el doble de lo que alegra encontrar $100",
            "Efecto Dotación: por qué una taza vale el doble apenas te dicen que es tuya",
            "Sistema 1 vs. Sistema 2: el piloto rápido que te hace fallar el acertijo del bate y la pelota",
            "Efecto Marco: cómo '90% libre de grasa' vence siempre a '10% de grasa'",
            "El truco de las suscripciones de prueba gratis basado en aversión a la pérdida",
        ],
        "fb_posts": [
            ("Placa 4:5 (Acertijo)", "Un bate y una pelota cuestan $1.10. El bate cuesta $1 más que la pelota. ¿Cuánto cuesta la pelota? (El 80% falla)"),
            ("Carrusel 4:5 (5 láminas)", "5 trampas de tu Sistema 1 descubiertas por el Nobel Daniel Kahneman"),
        ],
    },
    {
        "code": "L-24",
        "pilar": "1. Experimentos Clásicos",
        "title": "Expediente #24: Indefensión Aprendida — El Experimento Que Explica Por Qué la Gente Deja de Intentarlo (10 min)",
        "estado": "POR PRODUCIR",
        "shorts": [
            "Cómo Martin Seligman descubrió por accidente el mecanismo de la rendición mental",
            "Cuando la puerta se abre pero tu mente sigue creyendo que estás atrapado",
            "Los 3 filtros mentales que convierten un fracaso puntual en parálisis total",
            "El experimento con anagramas imposibles que bloqueó a universitarios en 10 minutos",
            "Cómo romper la indefensión aprendida con micro-victorias controlables",
        ],
        "fb_posts": [
            ("Placa 4:5 (Inspiración Real)", "A veces la jaula ya está abierta hace meses, pero tu cerebro sigue actuando como si estuviera cerrada"),
            ("Carrusel 4:5 (5 láminas)", "Qué es la indefensión aprendida y 4 pasos prácticos para salir de ella"),
        ],
    },
    {
        "code": "L-25",
        "pilar": "2. Psicología Oscura y Persuasión",
        "title": "Expediente #25: La Tríada Oscura en la Oficina y la Vida Diaria — Narcisismo, Maquiavelismo y Psicopatía (12 min)",
        "estado": "POR PRODUCIR",
        "shorts": [
            "Los 3 rasgos de la Tríada Oscura que la psicología estudia fuera del cine",
            "Por qué el encanto superficial suele confundirse con liderazgo real",
            "La diferencia real entre seguridad sana y narcisismo encubierto",
            "Cómo piensan los perfiles altamente maquiavélicos en una negociación",
            "La técnica 'Piedra Gris' para desactivar provocaciones sin entrar al juego",
        ],
        "fb_posts": [
            ("Placa 4:5 (Psicología Práctica)", "Narcisismo encubierto: no presume de ser superior, pero siempre se posiciona como víctima incomprendida"),
            ("Carrusel 4:5 (6 láminas)", "Tríada Oscura explicada con rigor científico (sin clichés de internet)"),
        ],
    },
    {
        "code": "L-26",
        "pilar": "5. Sueños, Memoria y Neurología",
        "title": "Expediente #26: El Poder Real del Efecto Placebo y Nocebo — Cuando Una Creencia Altera tu Cuerpo (11 min)",
        "estado": "POR PRODUCIR",
        "shorts": [
            "Por qué las pastillas placebo más caras o de color rojo generan mayor efecto",
            "Efecto Nocebo: cuando creer que algo te hará mal provoca síntomas físicos reales",
            "El experimento del placebo honesto: funcionó incluso sabiendo que era azúcar",
            "Por qué las cirugías simuladas de rodilla igualaron resultados en ensayos clínicos",
            "Cómo tu expectativa cambia literalmente los opioides naturales que libera tu cerebro",
        ],
        "fb_posts": [
            ("Placa 4:5 (Asombro Científico)", "Una cápsula roja estimula y una azul calma... incluso cuando ambas contienen exactamente lo mismo: nada"),
            ("Carrusel 4:5 (5 láminas)", "Placebo vs. Nocebo: hasta dónde llega realmente el poder de tus expectativas"),
        ],
    },
    {
        "code": "L-27",
        "pilar": "4. Relaciones y Conducta Social",
        "title": "Expediente #27: Efecto Pigmalión — Cómo las Expectativas de Otros Moldean en Quién Te Conviertes (10 min)",
        "estado": "POR PRODUCIR",
        "shorts": [
            "El experimento escolar de 1968 donde etiquetas al azar subieron el IQ real de alumnos",
            "Efecto Golem: el lado oscuro cuando alguien espera que fracases",
            "Los 4 micro-gestos inconscientes con los que tratas distinto a quien crees brillante",
            "Profecía autocumplida: cómo tu miedo al rechazo te hace actuar frío y provocarlo",
            "Cómo usar el Efecto Galatea (tus propias expectativas) a tu favor",
        ],
        "fb_posts": [
            ("Placa 4:5 (Debate)", "En 1968 eligieron alumnos AL AZAR y dijeron a sus profesores que eran genios. Al final del año, sus notas se dispararon"),
            ("Carrusel 4:5 (5 láminas)", "Efecto Pigmalión y Efecto Golem: el peso invisible de las etiquetas"),
        ],
    },
    {
        "code": "L-28",
        "pilar": "3. Sesgos Cognitivos",
        "title": "Expediente #28: Maratón PsicoMisterio — 15 Efectos Psicológicos Que Explican Casi Todo Lo Que Haces (20 min)",
        "estado": "POR PRODUCIR",
        "shorts": [
            "Efecto Barnum: por qué los horóscopos y tests virales parecen leerte la mente",
            "Efecto Streisand: por qué intentar censurar algo lo vuelve 100 veces más viral",
            "Efecto Diderot: por qué comprar una camisa nueva te hace gastar en todo lo demás",
            "Efecto de Mera Exposición: por qué una canción que odiabas te termina gustando",
        ],
        "fb_posts": [
            ("Placa 4:5 (Test Viral)", "Efecto Barnum: te doy 1 párrafo 'personalizado' y el 90% siente que describe su vida exacta"),
            ("Carrusel 4:5 (6 láminas)", "6 efectos psicológicos con nombres raros que vives cada semana"),
        ],
    },
]

# Construir calendario fecha por fecha desde 2026-12-10 hasta 2027-12-31
# Reglas de horario UTC-5 (Peru / Colombia / Ecuador):
# - Video Largo: Sabados 11:30 AM (en Dic 2026 - May 2027 cada 14 dias; desde Jun 2027 cada 14 o 10 dias hasta completar los 28 bloques en el año)
# - Shorts YT + Reels FB: Lunes, Miercoles, Viernes 18:30 (y Domingos desde Mar 2027)
# - Placas / Carruseles FB: Martes, Jueves, Sabados/Domingos 12:30 / 18:00

rows = []
short_counter = 1
fb_counter = 1

# Bloque 1 (L-01 Milgram ya publicado el 2026-12-09):
b1 = BLOQUES[0]
rows.append({
    "fecha": b1["fecha_largo"],
    "hora": "11:30",
    "plataforma": "YouTube (Largo)",
    "tipo": "LARGO",
    "codigo": b1["code"],
    "pilar": b1["pilar"],
    "titulo": b1["title"],
    "relacionado": "VIDEO ANCLA #01 (YA PUBLICADO — CONECTAR SHORTS S-001..S-005)",
    "estado": b1["estado"],
})

# Shorts de impulso para L-01 empezando HOY Jueves 10 Dic / Viernes 11 Dic -> Lun/Mie/Vie
b1_short_dates = [
    date(2026, 12, 11),  # Vie
    date(2026, 12, 14),  # Lun
    date(2026, 12, 16),  # Mie
    date(2026, 12, 18),  # Vie
    date(2026, 12, 21),  # Lun
]
for title, d in zip(b1["shorts"], b1_short_dates):
    rows.append({
        "fecha": d,
        "hora": "18:30",
        "plataforma": "YT Shorts + FB Reels",
        "tipo": "SHORT",
        "codigo": f"S-{short_counter:03d}",
        "pilar": b1["pilar"],
        "titulo": title,
        "relacionado": f"L-01 (YA PUBLICADO): {b1['title'][:48]}...",
        "estado": "PRIORIDAD ALTA — IMPULSAR L-01",
    })
    short_counter += 1

b1_fb_dates = [date(2026, 12, 12), date(2026, 12, 15), date(2026, 12, 19)]
for (fmt, txt), d in zip(b1["fb_posts"], b1_fb_dates):
    rows.append({
        "fecha": d,
        "hora": "12:30",
        "plataforma": "Facebook Página",
        "tipo": fmt,
        "codigo": f"FB-{fb_counter:03d}",
        "pilar": b1["pilar"],
        "titulo": txt,
        "relacionado": "Link a L-01 solo en 1er comentario",
        "estado": "POR PRODUCIR",
    })
    fb_counter += 1

# Bloques 2..28: Cada bloque dura 14 dias (Sabado Largo -> 5 Shorts Lun/Mie/Vie/Lun/Mie o Lun/Mie/Vie/Dom/Mar -> 2 Posts FB)
current_saturday = date(2026, 12, 26)  # L-02 Asch el Sabado 26 Dic 2026

for idx, b in enumerate(BLOQUES[1:], start=2):
    # Video Largo del bloque (Sabado 11:30 AM)
    rows.append({
        "fecha": current_saturday,
        "hora": "11:30",
        "plataforma": "YouTube (Largo)",
        "tipo": "LARGO",
        "codigo": b["code"],
        "pilar": b["pilar"],
        "titulo": b["title"],
        "relacionado": "VIDEO ANCLA DEL BLOQUE (se publica PRIMERO)",
        "estado": b["estado"],
    })

    # Offsets de Shorts dentro de las 2 semanas posteriores al Sabado (dias +2 Lun, +4 Mie, +6 Vie, +9 Lun, +11 Mie)
    offsets_5 = [2, 4, 6, 9, 11]
    offsets_4 = [2, 4, 6, 9]
    offsets = offsets_5 if len(b["shorts"]) == 5 else offsets_4

    for title, off in zip(b["shorts"], offsets):
        sd = current_saturday + timedelta(days=off)
        if sd > date(2027, 12, 31):
            break
        rows.append({
            "fecha": sd,
            "hora": "18:30",
            "plataforma": "YT Shorts + FB Reels",
            "tipo": "SHORT",
            "codigo": f"S-{short_counter:03d}",
            "pilar": b["pilar"],
            "titulo": title,
            "relacionado": f"{b['code']} (YA PUBLICADO): {b['title'][:45]}...",
            "estado": "POR PRODUCIR",
        })
        short_counter += 1

    # Posts de Facebook (Placa 4:5 el Martes +3 y Carrusel el Domingo +8)
    fb_offsets = [3, 8]
    for (fmt, txt), off in zip(b["fb_posts"], fb_offsets):
        fd = current_saturday + timedelta(days=off)
        if fd > date(2027, 12, 31):
            break
        rows.append({
            "fecha": fd,
            "hora": "12:30" if "Placa" in fmt else "18:00",
            "plataforma": "Facebook Página",
            "tipo": fmt,
            "codigo": f"FB-{fb_counter:03d}",
            "pilar": b["pilar"],
            "titulo": txt,
            "relacionado": f"Link a {b['code']} solo en 1er comentario",
            "estado": "POR PRODUCIR",
        })
        fb_counter += 1

    # Avanzar 14 dias hasta el siguiente Sabado (ultimos bloques compactados a 14 dias para cerrar justo en Dic 2027)
    current_saturday += timedelta(days=14)
    if current_saturday > date(2027, 12, 25):
        break

# Ordenar cronologicamente
rows.sort(key=lambda r: (r["fecha"], r["hora"], r["codigo"]))

# Contadores totales
total_largos = sum(1 for r in rows if r["tipo"] == "LARGO")
total_shorts = sum(1 for r in rows if r["tipo"] == "SHORT")
total_fb = sum(1 for r in rows if r["plataforma"] == "Facebook Página")

# 1) Escribir CSV (UTF-8 con BOM para Excel)
csv_path = os.path.join(OUT_DIR, "plan_anual_2026_2027.csv")
with open(csv_path, "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["Fecha", "Dia", "Hora (UTC-5)", "Plataforma", "Tipo", "Codigo", "Pilar", "Tema / Titulo", "Video Relacionado / Funnel", "Estado"])
    for r in rows:
        w.writerow([
            r["fecha"].isoformat(),
            DIAS_ES[r["fecha"].weekday()],
            r["hora"],
            r["plataforma"],
            r["tipo"],
            r["codigo"],
            r["pilar"],
            r["titulo"],
            r["relacionado"],
            r["estado"],
        ])

# 2) Escribir Markdown completo por meses
md_lines = [
    "# Estrategia de Monetización Rápida y Plan Anual V2 (Dic 2026 – Dic 2027)",
    "**Canal:** PsicoMisterio (`@PsicoMisterio`)  ",
    "**Estrategia clave V2:** **Video Largo PRIMERO → Shorts/Reels DESPUÉS + Placas 4:5 y Carruseles en Facebook** *(para aprovechar el 100% del pico de las primeras 48h con el botón 'Video relacionado' activo en YouTube y disparar comentarios/alcance en Facebook)*  ",
    "**Motor visual:** Blender 3.6 LTS (personajes 3D minimalistas estilizados + iluminación Noir Psicológico) → Remotion (subtítulos exactos `WordBoundary`, HUD y audio 0% copyright)  ",
    f"**Total planificado en 13 meses:** **{total_largos} Videos Largos** + **{total_shorts} Shorts/Reels** + **{total_fb} Placas/Carruseles de Facebook** (**{len(rows)} piezas totales**)",
    "",
    "---",
    "",
    "## 1. Los 7 Pilares Temáticos de PsicoMisterio",
    "1. **Experimentos Clásicos:** Milgram (`L-01`), Asch (`L-02`), Efecto Espectador, Prisión de Stanford, Malvavisco, Indefensión Aprendida.",
    "2. **Psicología Oscura y Persuasión:** Manipulación silenciosa, refuerzo intermitente, gaslighting, sectas/BITE, detección de mentiras, Tríada Oscura.",
    "3. **Sesgos Cognitivos:** Spotlight, costo hundido, Dunning-Kruger, paradoja de la elección, ilusión de control, Barnum/Streisand.",
    "4. **Relaciones y Conducta Social:** 4 estilos de apego, primera impresión en 100ms, atracción por incertidumbre, Efecto Pigmalión.",
    "5. **Sueños, Memoria y Neurología:** Parálisis del sueño, falsos recuerdos/Mandela, síndromes (Capgras/mano ajena), déjà vu, placebo/nocebo.",
    "6. **Dinero, Dopamina y Hábitos:** Secuestro dopaminérgico, precios psicológicos, burnout silencioso/Zeigarnik, aversión a la pérdida.",
    "7. **Casos Reales e Histeria Colectiva:** Phineas Gage, Paciente H.M., epidemia de la risa, Cueva de los Ladrones.",
    "",
    "---",
    "",
    "## 2. Reglas de Publicación y Embudo Multiplataforma (Hora Perú / Colombia / Ecuador · UTC-5)",
    "- **Videos Largos (YouTube 16:9, 8–12 min):** Sábados **11:30 AM** (cada 14 días → bloque ancla).",
    "- **Shorts YouTube + Facebook Reels (9:16, 40–55 s):** Lunes, Miércoles y Viernes **6:30 PM** (todos los Shorts enlazados al Largo del bloque desde el segundo 1; mismo MP4 limpio a Facebook Reels).",
    "- **Placas 4:5 (`1080×1350`) en Facebook:** Martes **12:30 PM** (render HD 3D desde Blender + pregunta debatible).",
    "- **Carruseles 4:5 (5–6 láminas) en Facebook:** Domingos **6:00 PM** (alto guardado y compartidos).",
    "- **Audio:** Subir tal cual en YouTube y Facebook (música original 0% copyright + voz cinematográfica + SFX → **100% de ingresos**).",
    "",
    "---",
    "",
    "## 3. Calendario Completo Fecha por Fecha (Dic 2026 – Dic 2027)",
    "> Versión editable para Excel / Google Sheets guardada en `plan_anual_2026_2027.csv`.",
    "",
]

# Agrupar por (year, month)
by_month = {}
for r in rows:
    key = (r["fecha"].year, r["fecha"].month)
    by_month.setdefault(key, []).append(r)

for (yr, mo) in sorted(by_month.keys()):
    items = by_month[(yr, mo)]
    n_l = sum(1 for x in items if x["tipo"] == "LARGO")
    n_s = sum(1 for x in items if x["tipo"] == "SHORT")
    n_f = sum(1 for x in items if x["plataforma"] == "Facebook Página")
    md_lines.append(f"### {MESES_ES[mo]} {yr} ({n_l} Largos · {n_s} Shorts/Reels · {n_f} Posts FB)")
    md_lines.append("")
    md_lines.append("| Fecha | Día | Hora | Plataforma | Código | Pilar | Tema / Título | Funnel / Relacionado | Estado |")
    md_lines.append("| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |")
    for x in items:
        badge = "**🎬 LARGO**" if x["tipo"] == "LARGO" else ("⚡ Short/Reel" if x["tipo"] == "SHORT" else f"🖼️ {x['tipo']}")
        md_lines.append(
            f"| {x['fecha'].isoformat()} | {DIAS_ES[x['fecha'].weekday()]} | {x['hora']} | {badge} | `{x['codigo']}` | {x['pilar']} | {x['titulo']} | {x['relacionado']} | {x['estado']} |"
        )
    md_lines.append("")

md_path = os.path.join(OUT_DIR, "estrategia_y_plan_anual_2026_2027.md")
with open(md_path, "w", encoding="utf-8") as f:
    f.write("\n".join(md_lines))

print(f"OK: {md_path}")
print(f"OK: {csv_path}")
print(f"Totales -> Largos: {total_largos}, Shorts/Reels: {total_shorts}, Posts FB: {total_fb}, Total: {len(rows)}")
