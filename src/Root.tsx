import React from "react";
import { Composition, Folder, Still } from "remotion";
import {
  PsicoAvatar,
  PsicoBannerYT,
  PsicoPortadaFB,
  PsicoWatermark,
} from "./branding/ChannelBranding";
import { FacebookCardTemplate } from "./facebook/FacebookCardTemplate";
import { FacebookCarouselSlide } from "./facebook/FacebookCarouselSlide";
import { FacebookShockCard } from "./facebook/FacebookShockCard";
import { FacebookVisualTestCard } from "./facebook/FacebookVisualTestCard";
import { ShortS001Milgram } from "./shorts/s001/ShortS001Milgram";
import { CoverS001 } from "./shorts/s001/CoverS001";
import s001Manifest from "./shorts/s001/s001_manifest.json";
import { ShortS002Frases } from "./shorts/s002/ShortS002Frases";
import { CoverS002 } from "./shorts/s002/CoverS002";
import s002Manifest from "./shorts/s002/s002_manifest.json";
import { ShortS003Agentico } from "./shorts/s003/ShortS003Agentico";
import { CoverS003 } from "./shorts/s003/CoverS003";
import s003Manifest from "./shorts/s003/s003_manifest.json";
import { ShortS004Escalonado } from "./shorts/s004/ShortS004Escalonado";
import { CoverS004 } from "./shorts/s004/CoverS004";
import s004Manifest from "./shorts/s004/s004_manifest.json";
import { ShortS005BataBlanca } from "./shorts/s005/ShortS005BataBlanca";
import { CoverS005 } from "./shorts/s005/CoverS005";
import s005Manifest from "./shorts/s005/s005_manifest.json";
import { ShortS006AschActores } from "./shorts/s006/ShortS006AschActores";
import { CoverS006 } from "./shorts/s006/CoverS006";
import s006Manifest from "./shorts/s006/s006_manifest.json";
import { ShortS007NumeroMagico } from "./shorts/s007/ShortS007NumeroMagico";
import { CoverS007 } from "./shorts/s007/CoverS007";
import s007Manifest from "./shorts/s007/s007_manifest.json";
import { ShortS008UnAliado } from "./shorts/s008/ShortS008UnAliado";
import { CoverS008 } from "./shorts/s008/CoverS008";
import s008Manifest from "./shorts/s008/s008_manifest.json";
import { ShortS009NormativaInformativa } from "./shorts/s009/ShortS009NormativaInformativa";
import { CoverS009 } from "./shorts/s009/CoverS009";
import s009Manifest from "./shorts/s009/s009_manifest.json";
import { ShortS010Truco3Seg } from "./shorts/s010/ShortS010Truco3Seg";
import { CoverS010 } from "./shorts/s010/CoverS010";
import s010Manifest from "./shorts/s010/s010_manifest.json";
import { LargoL02Asch } from "./largos/l02/LargoL02Asch";
import { ThumbL02 } from "./largos/l02/ThumbL02";
import l02Manifest from "./largos/l02/l02_manifest.json";
import { LargoL03Bugs } from "./largos/l03/LargoL03Bugs";
import { ThumbL03 } from "./largos/l03/ThumbL03";
import l03Manifest from "./largos/l03/l03_manifest.json";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Folder name="00-Branding-Canal">
        <Still
          id="PsicoMisterio-Avatar"
          component={PsicoAvatar}
          width={800}
          height={800}
        />
        <Still
          id="PsicoMisterio-BannerYT"
          component={PsicoBannerYT}
          width={2560}
          height={1440}
        />
        <Still
          id="PsicoMisterio-PortadaFB"
          component={PsicoPortadaFB}
          width={1640}
          height={624}
        />
        <Still
          id="PsicoMisterio-Watermark"
          component={PsicoWatermark}
          width={150}
          height={150}
        />
      </Folder>

      <Folder name="01-Facebook-Placas-4x5">
        <Still
          id="FB001-Milgram-Debate"
          component={FacebookCardTemplate}
          width={1080}
          height={1350}
          defaultProps={{
            expediente: "EXPEDIENTE #01 • YALE 1961",
            headlineTop: "EL 65% PRESIONÓ LA DESCARGA MÁXIMA",
            headlineHighlight: "SOLO POR UNA BATA BLANCA.",
            questionFooter:
              "¿En qué voltio crees honestamente que tú habrías dicho BASTA?",
            imageStaticPath: "renders/fb001_milgram_4x5.png",
          }}
        />

        {/* FB-002: Carrusel 4:5 (5 laminas hiperrealistas Noir) */}
        <Still
          id="FB002-01-Portada"
          component={FacebookCarouselSlide}
          width={1080}
          height={1350}
          defaultProps={{
            slideNumber: 1,
            totalSlides: 5,
            badgeText: "EXPEDIENTE #01 · PSICOLOGÍA LABORAL",
            accent: "amber",
            headlineTop: "LOS 4 MECANISMOS DE MILGRAM",
            headlineHighlight: "QUE HOY MOLDEAN TU OBEDIENCIA EN EL TRABAJO",
            bodyText:
              "En 1961 no hicieron falta amenazas para que el 65% cruzara su propio límite. Hoy la oficina usa exactamente los mismos 4 resortes invisibles.",
            footerCtaText: "Desliza para descubrir los 4 mecanismos →",
            isCover: true,
            imageStaticPath: "renders/fb002/fb002_raw_01.jpg",
          }}
        />
        <Still
          id="FB002-02-EstadoAgentico"
          component={FacebookCarouselSlide}
          width={1080}
          height={1350}
          defaultProps={{
            slideNumber: 2,
            totalSlides: 5,
            badgeText: "MECANISMO 01 / 04 · PILOTO AUTOMÁTICO",
            accent: "cyan",
            headlineTop: "ESTADO AGÉNTICO:",
            headlineHighlight: "«YO SOLO CUMPLO ÓRDENES»",
            bodyText:
              "Tu cerebro deja de sentirse autor de sus actos y pasa a verse como un simple instrumento. La responsabilidad moral se transfiere hacia arriba.",
            workExampleLabel: "EN TU TRABAJO HOY",
            workExampleText:
              "Ejecutar decisiones injustas o jornadas abusivas sin cuestionar porque «son instrucciones de gerencia».",
            footerCtaText: "Siguiente: la trampa que empieza en 15 voltios →",
            imageStaticPath: "renders/fb002/fb002_raw_02.jpg",
          }}
        />
        <Still
          id="FB002-03-CompromisoEscalonado"
          component={FacebookCarouselSlide}
          width={1080}
          height={1350}
          defaultProps={{
            slideNumber: 3,
            totalSlides: 5,
            badgeText: "MECANISMO 02 / 04 · TRAMPA GRADUAL",
            accent: "amber",
            headlineTop: "COMPROMISO ESCALONADO:",
            headlineHighlight: "NADIE EMPIEZA EN 450 VOLTIOS",
            bodyText:
              "Milgram subía de 15 en 15 voltios. Cada pequeño «sí» hace psicológicamente más difícil contradecirte y decir «basta» en el siguiente escalón.",
            workExampleLabel: "EN TU TRABAJO HOY",
            workExampleText:
              "«Solo respóndeme este correo el sábado» → meses después, disponibilidad 24/7 normalizada.",
            footerCtaText: "Siguiente: el efecto invisible de la bata blanca →",
            imageStaticPath: "renders/fb002/fb002_raw_03.jpg",
          }}
        />
        <Still
          id="FB002-04-AutoridadSimbolica"
          component={FacebookCarouselSlide}
          width={1080}
          height={1350}
          defaultProps={{
            slideNumber: 4,
            totalSlides: 5,
            badgeText: "MECANISMO 03 / 04 · LA BATA BLANCA",
            accent: "red",
            headlineTop: "AUTORIDAD SIMBÓLICA:",
            headlineHighlight: "EL CARGO QUE APAGA TU DUDA",
            bodyText:
              "Cuando Milgram cambió la bata blanca por ropa común, la obediencia se desplomó. El cerebro reacciona a símbolos de estatus antes que a la lógica.",
            workExampleLabel: "EN TU TRABAJO HOY",
            workExampleText:
              "Títulos ejecutivos, salas de juntas, correos con copia a Dirección y la frase «son políticas de la empresa».",
            footerCtaText: "Último mecanismo: por qué las pantallas endurecen →",
            imageStaticPath: "renders/fb002/fb002_raw_04.jpg",
          }}
        />
        <Still
          id="FB002-05-DistanciaMoral"
          component={FacebookCarouselSlide}
          width={1080}
          height={1350}
          defaultProps={{
            slideNumber: 5,
            totalSlides: 5,
            badgeText: "MECANISMO 04 / 04 · DESCONEXIÓN",
            accent: "amber",
            headlineTop: "DISTANCIA MORAL:",
            headlineHighlight: "CUANDO NO VES EL IMPACTO, OBEDECES MÁS",
            bodyText:
              "Al separar al alumno tras una pared, la obediencia se disparó. Hoy las pantallas, hojas de cálculo y métricas convierten personas en simples números.",
            footerCtaText:
              "💬 ¿Cuál de estos 4 mecanismos ves pasar MÁS en tu trabajo hoy? Te leo 👇 (Documental completo en el 1er comentario)",
            isFinalDebate: true,
            imageStaticPath: "renders/fb002/fb002_raw_05.jpg",
          }}
        />

        {/* FB-003: Placa 4:5 Dato Shock hiperrealista (40 psiquiatras <1% vs 65%) */}
        <Still
          id="FB003-Milgram-40Psiquiatras"
          component={FacebookShockCard}
          width={1080}
          height={1350}
          defaultProps={{
            expediente: "EXPEDIENTE #01 · DATO SHOCK · YALE 1961",
            statLeftLabel: "40 PSIQUIATRAS JURARON",
            statLeftValue: "<1%",
            statRightLabel: "REALIDAD EN YALE",
            statRightValue: "65%",
            headlineTop: "40 PSIQUIATRAS JURARON QUE MENOS DEL 1% LLEGARÍA AL FINAL.",
            headlineHighlight: "FALLARON POR 64 PUNTOS PORCENTUALES.",
            questionFooter:
              "¿Por qué crees que ni 40 expertos en conducta humana vieron venir el 65%? Te leo 👇",
            imageStaticPath: "renders/fb003/fb003_raw_yale1961.jpg",
          }}
        />

        {/* FB-004: Placa 4:5 Test Visual hiperrealista (Experimento de Asch, 1951) */}
        <Still
          id="FB004-Asch-TestVisual"
          component={FacebookVisualTestCard}
          width={1080}
          height={1350}
          defaultProps={{
            expediente: "EXPEDIENTE #02 · TEST VISUAL · ASCH 1951",
            testBadge: "TEST DE ASCH · SILLA #7",
            groupClaimLabel: "7 DESCONOCIDOS JURAN: «ES LA C»",
            headlineTop: "SI 7 PERSONAS EN UNA SALA JURAN QUE X MIDE IGUAL QUE C…",
            headlineHighlight: "¿CALLARÍAS O DISCUTIRÍAS?",
            questionFooter:
              "En 1951 el 75% negó lo que veía con sus propios ojos. ¿Qué habrías dicho tú en la Silla #7? Te leo 👇",
            imageStaticPath: "renders/fb004/fb004_raw_asch1951.jpg",
          }}
        />

        {/* FB-005: Carrusel 4:5 (6 laminas hiperrealistas Noir — Conformidad Social / Asch 1951) */}
        <Still
          id="FB005-01-Portada"
          component={FacebookCarouselSlide}
          width={1080}
          height={1350}
          defaultProps={{
            slideNumber: 1,
            totalSlides: 6,
            badgeText: "EXPEDIENTE #02 · PSICOLOGÍA SOCIAL",
            accent: "amber",
            headlineTop: "5 SEÑALES DE QUE ESTÁS CEDIENDO A LA",
            headlineHighlight: "CONFORMIDAD SOCIAL SIN DARTE CUENTA",
            bodyText:
              "En 1951 Solomon Asch probó que el 75% niega lo evidente para no quedar solo en una sala. Hoy no hace falta un laboratorio: ocurre a diario.",
            footerCtaText: "Desliza para detectar las 5 señales invisibles →",
            isCover: true,
            imageStaticPath: "renders/fb005/fb005_raw_01.jpg",
            imageObjectPosition: "50% 35%",
          }}
        />
        <Still
          id="FB005-02-Senal01-Autoeditar"
          component={FacebookCarouselSlide}
          width={1080}
          height={1350}
          defaultProps={{
            slideNumber: 2,
            totalSlides: 6,
            badgeText: "SEÑAL 01 / 05 · AUTOCENSURA PREVENTIVA",
            accent: "cyan",
            headlineTop: "SUAVIZAS TU OPINIÓN",
            headlineHighlight: "ANTES DE TERMINAR LA FRASE",
            bodyText:
              "Empiezas con un punto válido, notas dos cejas levantadas en la mesa y al instante añades: «aunque bueno, quizá exagero». Editas tu verdad en vivo.",
            workExampleLabel: "EN TU DÍA A DÍA",
            workExampleText:
              "Retirar un argumento sólido en una reunión o cena apenas percibes el primer silencio incómodo.",
            footerCtaText: "Señal 02: el instante en que escaneas al grupo →",
            imageStaticPath: "renders/fb005/fb005_raw_02.jpg",
            imageObjectPosition: "50% 30%",
          }}
        />
        <Still
          id="FB005-03-Senal02-MirarAlGrupo"
          component={FacebookCarouselSlide}
          width={1080}
          height={1350}
          defaultProps={{
            slideNumber: 3,
            totalSlides: 6,
            badgeText: "SEÑAL 02 / 05 · INFLUENCIA INFORMATIVA",
            accent: "amber",
            headlineTop: "BUSCAS REACCIONES AJENAS",
            headlineHighlight: "ANTES DE DECIDIR QUÉ OPINAS",
            bodyText:
              "Antes de votar, reírte o aprobar algo, miras los rostros cercanos. Tu cerebro confunde «todos coinciden» con «tienen razón», incluso ante un error obvio.",
            workExampleLabel: "EN TU DÍA A DÍA",
            workExampleText:
              "Esperar a ver qué responden los primeros tres en el chat de trabajo antes de escribir tu propia postura.",
            footerCtaText: "Señal 03: por qué dices «sí» pensando «no» →",
            imageStaticPath: "renders/fb005/fb005_raw_03.jpg",
            imageObjectPosition: "50% 25%",
          }}
        />
        <Still
          id="FB005-04-Senal03-AsentirEnSilencio"
          component={FacebookCarouselSlide}
          width={1080}
          height={1350}
          defaultProps={{
            slideNumber: 4,
            totalSlides: 6,
            badgeText: "SEÑAL 03 / 05 · INFLUENCIA NORMATIVA",
            accent: "red",
            headlineTop: "ASIENTES EN SILENCIO",
            headlineHighlight: "PARA NO SER «EL INCÓMODO»",
            bodyText:
              "En las entrevistas de Asch, la mayoría sabía que el grupo mentía… pero cedió por miedo al rechazo. La amígdala procesa la exclusión como dolor físico real.",
            workExampleLabel: "EN TU DÍA A DÍA",
            workExampleText:
              "Aprobar una mala idea en sala y desahogarte diez minutos después en el pasillo: «yo sabía que saldría mal».",
            footerCtaText: "Señal 04: cuando la presión altera hasta tus ojos →",
            imageStaticPath: "renders/fb005/fb005_raw_04.jpg",
            imageObjectPosition: "50% 28%",
          }}
        />
        <Still
          id="FB005-05-Senal04-DudarDeTusOjos"
          component={FacebookCarouselSlide}
          width={1080}
          height={1350}
          defaultProps={{
            slideNumber: 5,
            totalSlides: 6,
            badgeText: "SEÑAL 04 / 05 · DISTORSIÓN PERCEPTIVA",
            accent: "cyan",
            headlineTop: "EMPIEZAS A DUDAR",
            headlineHighlight: "DE LO QUE VISTE CON TUS OJOS",
            bodyText:
              "Escáneres fMRI demostraron que la unanimidad del grupo no solo cambia lo que dices: activa áreas visuales para convencerte de que tú te equivocaste.",
            workExampleLabel: "EN TU DÍA A DÍA",
            workExampleText:
              "Releer un mensaje evidente tres veces porque todo el grupo insiste en que «lo interpretaste mal».",
            footerCtaText: "Señal 05 y el antídoto de Asch para romper el muro →",
            imageStaticPath: "renders/fb005/fb005_raw_05.jpg",
            imageObjectPosition: "50% 35%",
          }}
        />
        <Still
          id="FB005-06-Senal05-EsperarAliado"
          component={FacebookCarouselSlide}
          width={1080}
          height={1350}
          defaultProps={{
            slideNumber: 6,
            totalSlides: 6,
            badgeText: "SEÑAL 05 / 05 · EL EFECTO DEL PRIMER ALIADO",
            accent: "emerald",
            headlineTop: "ESPERAS A QUE OTRO",
            headlineHighlight: "ROMPA EL SILENCIO PRIMERO",
            bodyText:
              "Casi todos piensan lo mismo que tú, pero nadie habla primero. Asch probó que basta UNA sola voz distinta para desplomar la presión social del 37% al 5.5%.",
            footerCtaText:
              "💬 Con total honestidad: ¿en cuál de estas 5 señales te has sorprendido cayendo últimamente? Te leo 👇 (Documental de Asch en el 1er comentario)",
            isFinalDebate: true,
            imageStaticPath: "renders/fb005/fb005_raw_06.jpg",
            imageObjectPosition: "50% 30%",
          }}
        />
      </Folder>

      <Folder name="02-Shorts-3D-Blender">
        <Composition
          id="S001-Milgram-65"
          component={ShortS001Milgram}
          durationInFrames={s001Manifest.totalFrames30}
          fps={30}
          width={1080}
          height={1920}
        />
        <Still
          id="S001-Cover-9x16"
          component={CoverS001}
          width={1080}
          height={1920}
        />
        <Composition
          id="S002-Frases-Obediencia"
          component={ShortS002Frases}
          durationInFrames={s002Manifest.totalFrames30}
          fps={30}
          width={1080}
          height={1920}
        />
        <Still
          id="S002-Cover-9x16"
          component={CoverS002}
          width={1080}
          height={1920}
        />
        <Composition
          id="S003-Estado-Agentico"
          component={ShortS003Agentico}
          durationInFrames={s003Manifest.totalFrames30}
          fps={30}
          width={1080}
          height={1920}
        />
        <Still
          id="S003-Cover-9x16"
          component={CoverS003}
          width={1080}
          height={1920}
        />
        <Composition
          id="S004-Compromiso-Escalonado"
          component={ShortS004Escalonado}
          durationInFrames={s004Manifest.totalFrames30}
          fps={30}
          width={1080}
          height={1920}
        />
        <Still
          id="S004-Cover-9x16"
          component={CoverS004}
          width={1080}
          height={1920}
        />
        <Composition
          id="S005-Bata-Blanca"
          component={ShortS005BataBlanca}
          durationInFrames={s005Manifest.totalFrames30}
          fps={30}
          width={1080}
          height={1920}
        />
        <Still
          id="S005-Cover-9x16"
          component={CoverS005}
          width={1080}
          height={1920}
        />
        <Composition
          id="S006-Asch-7Actores"
          component={ShortS006AschActores}
          durationInFrames={s006Manifest.totalFrames30}
          fps={30}
          width={1080}
          height={1920}
        />
        <Still
          id="S006-Cover-9x16"
          component={CoverS006}
          width={1080}
          height={1920}
        />
        <Composition
          id="S007-Numero-Magico"
          component={ShortS007NumeroMagico}
          durationInFrames={s007Manifest.totalFrames30}
          fps={30}
          width={1080}
          height={1920}
        />
        <Still
          id="S007-Cover-9x16"
          component={CoverS007}
          width={1080}
          height={1920}
        />
        <Composition
          id="S008-Un-Aliado"
          component={ShortS008UnAliado}
          durationInFrames={s008Manifest.totalFrames30}
          fps={30}
          width={1080}
          height={1920}
        />
        <Still
          id="S008-Cover-9x16"
          component={CoverS008}
          width={1080}
          height={1920}
        />
        <Composition
          id="S009-Normativa-Informativa"
          component={ShortS009NormativaInformativa}
          durationInFrames={s009Manifest.totalFrames30}
          fps={30}
          width={1080}
          height={1920}
        />
        <Still
          id="S009-Cover-9x16"
          component={CoverS009}
          width={1080}
          height={1920}
        />
        <Composition
          id="S010-Truco-3Seg"
          component={ShortS010Truco3Seg}
          durationInFrames={s010Manifest.totalFrames30}
          fps={30}
          width={1080}
          height={1920}
        />
        <Still
          id="S010-Cover-9x16"
          component={CoverS010}
          width={1080}
          height={1920}
        />
      </Folder>

      <Folder name="03-Videos-Largos-16x9">
        <Composition
          id="L02-Experimento-Asch"
          component={LargoL02Asch}
          durationInFrames={l02Manifest.totalFrames30}
          fps={30}
          width={1920}
          height={1080}
        />
        <Still
          id="L02-Thumb-16x9"
          component={ThumbL02}
          width={1280}
          height={720}
        />
        <Composition
          id="L03-7-Bugs-Cerebro"
          component={LargoL03Bugs}
          durationInFrames={l03Manifest.totalFrames30}
          fps={30}
          width={1920}
          height={1080}
        />
        <Still
          id="L03-Thumb-16x9"
          component={ThumbL03}
          width={1280}
          height={720}
        />
      </Folder>
    </>
  );
};
