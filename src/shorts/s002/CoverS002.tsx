import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { PSICO_BRAND } from "../../branding/ChannelBranding";

/**
 * Portada vertical 9:16 (1080x1920) de alto CTR para Short/Reel S-002 (Las 4 Frases de Milgram).
 */
export const CoverS002: React.FC = () => {
  return (
    <AbsoluteFill
      style={{
        backgroundColor: PSICO_BRAND.bgDark,
        fontFamily: "'Montserrat', 'Segoe UI', 'Arial Black', sans-serif",
        overflow: "hidden",
      }}
    >
      <Img
        src={staticFile("renders/s002/cover_raw_9x16.png")}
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
            "linear-gradient(180deg, rgba(6,10,18,0.92) 0%, rgba(6,10,18,0.36) 24%, rgba(6,10,18,0.08) 52%, rgba(6,10,18,0.88) 76%, rgba(6,10,18,0.98) 100%)",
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
          EXPEDIENTE #01 · YALE 1961
        </div>
        <div style={{ fontSize: 24, fontWeight: 900, letterSpacing: 2 }}>
          <span style={{ color: "#F8FAFC" }}>PSICO</span>
          <span style={{ color: PSICO_BRAND.accentAmber }}>MISTERIO</span>
        </div>
      </div>

      {/* Numero protagonista arriba */}
      <div
        style={{
          position: "absolute",
          top: 196,
          left: 56,
          right: 56,
          textAlign: "center",
        }}
      >
        <div
          style={{
            fontSize: 28,
            fontWeight: 800,
            letterSpacing: 4,
            color: PSICO_BRAND.accentCyan,
          }}
        >
          PROTOCOLO SECRETO DE OBEDIENCIA
        </div>
        <div
          style={{
            fontSize: 108,
            fontWeight: 900,
            color: PSICO_BRAND.accentAmber,
            lineHeight: 1.0,
            marginTop: 8,
            textShadow: "0 10px 34px rgba(245,158,11,0.45)",
          }}
        >
          4 FRASES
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
            fontSize: 60,
            fontWeight: 900,
            lineHeight: 1.08,
            color: "#F8FAFC",
            textTransform: "uppercase",
            textShadow: "0 8px 28px rgba(0,0,0,0.92)",
          }}
        >
          PARA HACERTE OBEDECER{" "}
          <span style={{ color: PSICO_BRAND.accentRed }}>SIN AMENAZAS</span>
        </div>

        <div
          style={{
            alignSelf: "center",
            padding: "12px 28px",
            borderRadius: 999,
            background: "rgba(56,189,248,0.18)",
            border: `2px solid ${PSICO_BRAND.accentCyan}`,
            color: "#E0F2FE",
            fontSize: 26,
            fontWeight: 800,
            letterSpacing: 1.5,
          }}
        >
          EL EXPERIMENTO DE MILGRAM
        </div>
      </div>
    </AbsoluteFill>
  );
};
