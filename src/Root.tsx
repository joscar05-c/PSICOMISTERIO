import React from "react";
import { Composition, Folder, Still } from "remotion";
import {
  PsicoAvatar,
  PsicoBannerYT,
  PsicoPortadaFB,
  PsicoWatermark,
} from "./branding/ChannelBranding";
import { FacebookCardTemplate } from "./facebook/FacebookCardTemplate";
import { ShortS001Milgram } from "./shorts/s001/ShortS001Milgram";
import { CoverS001 } from "./shorts/s001/CoverS001";
import s001Manifest from "./shorts/s001/s001_manifest.json";
import { ShortS002Frases } from "./shorts/s002/ShortS002Frases";
import { CoverS002 } from "./shorts/s002/CoverS002";
import s002Manifest from "./shorts/s002/s002_manifest.json";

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
      </Folder>
    </>
  );
};
