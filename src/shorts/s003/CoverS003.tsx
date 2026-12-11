import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { PSICO_BRAND } from "../../branding/ChannelBranding";

/**
 * Portada vertical 9:16 (1080x1920) de alto CTR para Short/Reel S-003 (Estado Agentico).
 */
export const CoverS003: React.FC = () => {
  return (
    <AbsoluteFill
      style={{
        backgroundColor: PSICO_BRAND.bgDark,
        fontFamily: "'Montserrat', 'Segoe UI', 'Arial Black', sans-serif",
        overflow: "hidden",
      }}
    >
      <Img
        src={staticFile("renders/s003/cover_raw_9x16.png")}
        style={{
          width: "100%",
          height: "100%",
          objectFit: "cover",
          filter: "contrast(1.08) saturate(1.12)",
        }}
      />

      <AbsoluteFill
        style={{
          background:
            "linear-gradient(180deg, rgba(6,10,18,0.92) 0%, rgba(6,10,18,0.34) 24%, rgba(6,10,18,0.08) 52%, rgba(6,10,18,0.88) 76%, rgba(6,10,18,0.98) 100%)",
        }}
      />

      {/* Header */}
      <div
        style={{
          position: "absolute",
          top: 86,
          left: 56,
          right: 56,
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
        }}
      >
        <div
          style={{
            padding: "10px 20px",
            borderRadius: 8,
            background: "rgba(56,189,248,0.16)",
            border: `2px solid ${PSICO_BRAND.accentCyan}`,
            color: PSICO_BRAND.accentCyan,
            fontSize: 24,
            fontWeight: 900,
            letterSpacing: 3,
          }}
        >
          EXPEDIENTE #01 · MILGRAM
        </div>
        <div style={{ fontSize: 24, fontWeight: 900, letterSpacing: 2 }}>
          <span style={{ color: "#F8FAFC" }}>PSICO</span>
          <span style={{ color: PSICO_BRAND.accentAmber }}>MISTERIO</span>
        </div>
      </div>

      {/* Titulo superior */}
      <div
        style={{
          position: "absolute",
          top: 192,
          left: 56,
          right: 56,
          textAlign: "center",
        }}
      >
        <div
          style={{
            fontSize: 26,
            fontWeight: 800,
            letterSpacing: 4,
            color: PSICO_BRAND.accentAmber,
          }}
        >
          EL INTERRUPTOR MENTAL OCULTO
        </div>
        <div
          style={{
            fontSize: 82,
            fontWeight: 900,
            color: PSICO_BRAND.accentCyan,
            lineHeight: 1.0,
            marginTop: 10,
            textShadow: "0 10px 34px rgba(56,189,248,0.48)",
          }}
        >
          ESTADO AGÉNTICO
        </div>
      </div>

      {/* Titular inferior */}
      <div
        style={{
          position: "absolute",
          bottom: 128,
          left: 56,
          right: 56,
          display: "flex",
          flexDirection: "column",
          gap: 18,
          textAlign: "center",
        }}
      >
        <div
          style={{
            fontSize: 58,
            fontWeight: 900,
            lineHeight: 1.08,
            color: "#F8FAFC",
            textTransform: "uppercase",
            textShadow: "0 8px 28px rgba(0,0,0,0.92)",
          }}
        >
          EL PILOTO AUTOMÁTICO QUE{" "}
          <span style={{ color: PSICO_BRAND.accentRed }}>APAGA TU CULPA</span>
        </div>

        <div
          style={{
            alignSelf: "center",
            padding: "12px 28px",
            borderRadius: 999,
            background: "rgba(245,158,11,0.18)",
            border: `2px solid ${PSICO_BRAND.accentAmber}`,
            color: "#FEF3C7",
            fontSize: 26,
            fontWeight: 800,
            letterSpacing: 1.5,
          }}
        >
          + CÓMO ROMPERLO EN 5 SEGUNDOS
        </div>
      </div>
    </AbsoluteFill>
  );
};
