import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { PSICO_BRAND } from "../branding/ChannelBranding";

export type FacebookCardProps = {
  expediente: string;
  headlineTop: string;
  headlineHighlight: string;
  questionFooter: string;
  imageStaticPath: string;
};

/**
 * Plantilla reutilizable para Placas / Fotos Virales 4:5 (1080 x 1350) en Facebook.
 * Combina render 3D de Blender + titular de alto contraste + pregunta debatible.
 */
export const FacebookCardTemplate: React.FC<FacebookCardProps> = ({
  expediente,
  headlineTop,
  headlineHighlight,
  questionFooter,
  imageStaticPath,
}) => {
  return (
    <AbsoluteFill
      style={{
        backgroundColor: PSICO_BRAND.bgDark,
        fontFamily: "'Montserrat', 'Segoe UI', 'Arial Black', sans-serif",
        overflow: "hidden",
      }}
    >
      <Img
        src={staticFile(imageStaticPath)}
        style={{
          width: "100%",
          height: "100%",
          objectFit: "cover",
        }}
      />

      {/* Degradados superior e inferior para lectura impecable en movil */}
      <AbsoluteFill
        style={{
          background:
            "linear-gradient(180deg, rgba(7,11,20,0.92) 0%, rgba(7,11,20,0.35) 30%, rgba(7,11,20,0.18) 58%, rgba(7,11,20,0.95) 88%, rgba(7,11,20,0.99) 100%)",
        }}
      />

      {/* Header Expediente */}
      <div
        style={{
          position: "absolute",
          top: 44,
          left: 54,
          right: 54,
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
        }}
      >
        <div
          style={{
            padding: "8px 18px",
            borderRadius: 6,
            background: "rgba(56,189,248,0.16)",
            border: `2px solid ${PSICO_BRAND.accentCyan}`,
            color: PSICO_BRAND.accentCyan,
            fontSize: 22,
            fontWeight: 800,
            letterSpacing: 3,
          }}
        >
          {expediente}
        </div>
        <div style={{ fontSize: 24, fontWeight: 900, letterSpacing: 2 }}>
          <span style={{ color: "#F8FAFC" }}>PSICO</span>
          <span style={{ color: PSICO_BRAND.accentAmber }}>MISTERIO</span>
        </div>
      </div>

      {/* Bloque Inferior de Impacto + Pregunta Debatible */}
      <div
        style={{
          position: "absolute",
          bottom: 58,
          left: 54,
          right: 54,
          display: "flex",
          flexDirection: "column",
          gap: 20,
        }}
      >
        <div
          style={{
            fontSize: 52,
            fontWeight: 900,
            lineHeight: 1.12,
            color: "#F8FAFC",
            textShadow: "0 6px 24px rgba(0,0,0,0.85)",
          }}
        >
          {headlineTop}{" "}
          <span style={{ color: PSICO_BRAND.accentAmber }}>{headlineHighlight}</span>
        </div>

        <div
          style={{
            padding: "20px 26px",
            borderRadius: 14,
            background: "rgba(15, 23, 42, 0.90)",
            borderLeft: `6px solid ${PSICO_BRAND.accentRed}`,
            fontSize: 30,
            fontWeight: 700,
            lineHeight: 1.3,
            color: "#E2E8F0",
          }}
        >
          💬 {questionFooter}
        </div>
      </div>
    </AbsoluteFill>
  );
};
