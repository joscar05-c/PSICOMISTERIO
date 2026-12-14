import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { PSICO_BRAND } from "../../branding/ChannelBranding";

/**
 * Portada vertical 9:16 (1080x1920) de alto CTR para Short/Reel S-006 (Experimento de Asch: 7 Actores).
 */
export const CoverS006: React.FC = () => {
  return (
    <AbsoluteFill
      style={{
        backgroundColor: PSICO_BRAND.bgDark,
        fontFamily: "'Montserrat', 'Segoe UI', 'Arial Black', sans-serif",
        overflow: "hidden",
      }}
    >
      <Img
        src={staticFile("renders/s006/cover_raw_9x16.png")}
        style={{
          width: "100%",
          height: "100%",
          objectFit: "cover",
          filter: "contrast(1.08) saturate(1.12)",
        }}
      />

      {/* Degradado superior e inferior para maxima legibilidad en el feed */}
      <AbsoluteFill
        style={{
          background:
            "linear-gradient(180deg, rgba(6,10,20,0.86) 0%, rgba(6,10,20,0.20) 34%, rgba(6,10,20,0.12) 66%, rgba(6,10,20,0.92) 100%)",
        }}
      />

      {/* Header Superior */}
      <div
        style={{
          position: "absolute",
          top: 56,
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
          EXPEDIENTE #02 · ASCH 1951
        </div>
        <div style={{ fontSize: 24, fontWeight: 900, letterSpacing: 2 }}>
          <span style={{ color: "#F8FAFC" }}>PSICO</span>
          <span style={{ color: PSICO_BRAND.accentAmber }}>MISTERIO</span>
        </div>
      </div>

      {/* Dato Shock Arriba (despejado sobre las barras) */}
      <div
        style={{
          position: "absolute",
          top: 132,
          left: 56,
          right: 56,
          textAlign: "center",
        }}
      >
        <div
          style={{
            fontSize: 25,
            fontWeight: 800,
            letterSpacing: 4,
            color: "#CBD5E1",
          }}
        >
          7 ACTORES VS 1 PERSONA
        </div>
        <div
          style={{
            marginTop: 4,
            fontSize: 92,
            fontWeight: 900,
            lineHeight: 1.0,
            color: PSICO_BRAND.accentRed,
            textShadow: "0 8px 34px rgba(239,68,68,0.62)",
          }}
        >
          75% MINTIÓ
        </div>
      </div>

      {/* Titular Principal Abajo */}
      <div
        style={{
          position: "absolute",
          bottom: 120,
          left: 56,
          right: 56,
          textAlign: "center",
        }}
      >
        <div
          style={{
            fontSize: 58,
            fontWeight: 900,
            lineHeight: 1.06,
            color: "#F8FAFC",
            textShadow: "0 6px 26px rgba(0,0,0,0.95)",
          }}
        >
          NEGARON LO QUE
          <br />
          <span style={{ color: PSICO_BRAND.accentAmber }}>VEÍAN SUS OJOS</span>
        </div>
        <div
          style={{
            marginTop: 22,
            display: "inline-block",
            padding: "12px 28px",
            borderRadius: 999,
            background: "rgba(56,189,248,0.16)",
            border: `2px solid ${PSICO_BRAND.accentCyan}`,
            color: "#E0F2FE",
            fontSize: 24,
            fontWeight: 800,
            letterSpacing: 2,
          }}
        >
          CONFORMIDAD SOCIAL · SWARTHMORE
        </div>
      </div>
    </AbsoluteFill>
  );
};
