import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { PSICO_BRAND } from "../branding/ChannelBranding";

export type FacebookShockCardProps = {
  expediente: string;
  statLeftLabel: string;
  statLeftValue: string;
  statRightLabel: string;
  statRightValue: string;
  headlineTop: string;
  headlineHighlight: string;
  questionFooter: string;
  imageStaticPath: string;
};

/**
 * Plantilla editorial hiperrealista para Placas de Dato Shock 4:5 (1080x1350) en Facebook.
 * Incluye comparativa numerica de alto impacto arriba + titular + pregunta debatible abajo.
 */
export const FacebookShockCard: React.FC<FacebookShockCardProps> = ({
  expediente,
  statLeftLabel,
  statLeftValue,
  statRightLabel,
  statRightValue,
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
          filter: "contrast(1.07) saturate(1.05)",
        }}
      />

      {/* Degradados Noir superior e inferior para maxima legibilidad movil */}
      <AbsoluteFill
        style={{
          background:
            "linear-gradient(180deg, rgba(6,10,18,0.94) 0%, rgba(6,10,18,0.68) 22%, rgba(6,10,18,0.12) 42%, rgba(6,10,18,0.12) 56%, rgba(6,10,18,0.92) 78%, rgba(6,10,18,0.99) 100%)",
        }}
      />

      {/* Header Expediente */}
      <div
        style={{
          position: "absolute",
          top: 40,
          left: 52,
          right: 52,
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
        }}
      >
        <div
          style={{
            display: "flex",
            alignItems: "center",
            gap: 10,
            padding: "8px 18px",
            borderRadius: 8,
            background: "rgba(9, 14, 26, 0.82)",
            border: `2px solid ${PSICO_BRAND.accentCyan}`,
          }}
        >
          <div
            style={{
              width: 10,
              height: 10,
              borderRadius: "50%",
              backgroundColor: PSICO_BRAND.accentCyan,
              boxShadow: `0 0 12px ${PSICO_BRAND.accentCyan}`,
            }}
          />
          <span
            style={{
              color: PSICO_BRAND.accentCyan,
              fontSize: 20,
              fontWeight: 900,
              letterSpacing: 2.4,
            }}
          >
            {expediente}
          </span>
        </div>

        <div style={{ fontSize: 24, fontWeight: 900, letterSpacing: 2 }}>
          <span style={{ color: "#F8FAFC" }}>PSICO</span>
          <span style={{ color: PSICO_BRAND.accentAmber }}>MISTERIO</span>
        </div>
      </div>

      {/* Comparativa Numerica de Impacto (arriba, sin tapar los rostros centrales) */}
      <div
        style={{
          position: "absolute",
          top: 118,
          left: 52,
          right: 52,
          display: "flex",
          justifyContent: "center",
          alignItems: "center",
          gap: 24,
        }}
      >
        <div
          style={{
            flex: 1,
            padding: "14px 20px",
            borderRadius: 12,
            background: "rgba(15, 23, 42, 0.82)",
            border: `1.5px solid ${PSICO_BRAND.accentCyan}88`,
            textAlign: "center",
          }}
        >
          <div
            style={{
              fontSize: 17,
              fontWeight: 800,
              letterSpacing: 2,
              color: "#94A3B8",
              textTransform: "uppercase",
            }}
          >
            {statLeftLabel}
          </div>
          <div
            style={{
              fontSize: 70,
              fontWeight: 900,
              lineHeight: 1.0,
              marginTop: 4,
              color: PSICO_BRAND.accentCyan,
              textShadow: "0 6px 22px rgba(56,189,248,0.45)",
            }}
          >
            {statLeftValue}
          </div>
        </div>

        <div
          style={{
            fontSize: 30,
            fontWeight: 900,
            color: PSICO_BRAND.accentAmber,
            letterSpacing: 2,
          }}
        >
          VS
        </div>

        <div
          style={{
            flex: 1,
            padding: "14px 20px",
            borderRadius: 12,
            background: "rgba(15, 23, 42, 0.82)",
            border: `1.5px solid ${PSICO_BRAND.accentRed}99`,
            textAlign: "center",
          }}
        >
          <div
            style={{
              fontSize: 17,
              fontWeight: 800,
              letterSpacing: 2,
              color: "#FCA5A5",
              textTransform: "uppercase",
            }}
          >
            {statRightLabel}
          </div>
          <div
            style={{
              fontSize: 70,
              fontWeight: 900,
              lineHeight: 1.0,
              marginTop: 4,
              color: PSICO_BRAND.accentRed,
              textShadow: "0 6px 26px rgba(239,68,68,0.55)",
            }}
          >
            {statRightValue}
          </div>
        </div>
      </div>

      {/* Bloque Inferior de Impacto + Pregunta Debatible */}
      <div
        style={{
          position: "absolute",
          bottom: 48,
          left: 52,
          right: 52,
          display: "flex",
          flexDirection: "column",
          gap: 18,
        }}
      >
        <div
          style={{
            fontSize: 44,
            fontWeight: 900,
            lineHeight: 1.12,
            color: "#F8FAFC",
            textTransform: "uppercase",
            textShadow: "0 6px 24px rgba(0,0,0,0.92)",
          }}
        >
          {headlineTop}{" "}
          <span style={{ color: PSICO_BRAND.accentAmber }}>{headlineHighlight}</span>
        </div>

        <div
          style={{
            padding: "18px 24px",
            borderRadius: 12,
            background: "rgba(15, 23, 42, 0.90)",
            borderLeft: `6px solid ${PSICO_BRAND.accentRed}`,
            fontSize: 27,
            fontWeight: 700,
            lineHeight: 1.32,
            color: "#E2E8F0",
          }}
        >
          💬 {questionFooter}
        </div>
      </div>
    </AbsoluteFill>
  );
};
