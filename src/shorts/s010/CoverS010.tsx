import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { PSICO_BRAND } from "../../branding/ChannelBranding";

/**
 * Portada vertical 9:16 (1080x1920) de alto CTR para Short/Reel S-010
 * (El Truco de 3 Segundos contra la Presion de Grupo — Asch 1951).
 */
export const CoverS010: React.FC = () => {
  return (
    <AbsoluteFill
      style={{
        backgroundColor: PSICO_BRAND.bgDark,
        fontFamily: "'Montserrat', 'Segoe UI', 'Arial Black', sans-serif",
        overflow: "hidden",
      }}
    >
      <Img
        src={staticFile("renders/s010/cover_raw_9x16.png")}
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
            "linear-gradient(180deg, rgba(6,10,20,0.88) 0%, rgba(6,10,20,0.22) 34%, rgba(6,10,20,0.12) 66%, rgba(6,10,20,0.92) 100%)",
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
            background: "rgba(245,158,11,0.16)",
            border: `2px solid ${PSICO_BRAND.accentAmber}`,
            color: PSICO_BRAND.accentAmber,
            fontSize: 24,
            fontWeight: 900,
            letterSpacing: 3,
          }}
        >
          EXPEDIENTE #02 · ANTÍDOTO
        </div>
        <div style={{ fontSize: 24, fontWeight: 900, letterSpacing: 2 }}>
          <span style={{ color: "#F8FAFC" }}>PSICO</span>
          <span style={{ color: PSICO_BRAND.accentAmber }}>MISTERIO</span>
        </div>
      </div>

      {/* Dato Superior: REGLA DE 3 SEGUNDOS */}
      <div
        style={{
          position: "absolute",
          top: 130,
          left: 48,
          right: 48,
          textAlign: "center",
        }}
      >
        <div
          style={{
            fontSize: 23,
            fontWeight: 800,
            letterSpacing: 3.5,
            color: "#CBD5E1",
          }}
        >
          ANTÍDOTO EN REUNIONES REALES
        </div>
        <div
          style={{
            display: "flex",
            justifyContent: "center",
            alignItems: "baseline",
            gap: 16,
            marginTop: 6,
          }}
        >
          <span
            style={{
              fontSize: 78,
              fontWeight: 900,
              lineHeight: 1.0,
              color: PSICO_BRAND.accentAmber,
              textShadow: "0 8px 30px rgba(245,158,11,0.58)",
            }}
          >
            3 SEG
          </span>
          <span style={{ fontSize: 38, fontWeight: 900, color: "#94A3B8" }}>→</span>
          <span
            style={{
              fontSize: 64,
              fontWeight: 900,
              lineHeight: 1.0,
              color: PSICO_BRAND.accentCyan,
              textShadow: "0 8px 28px rgba(56,189,248,0.58)",
            }}
          >
            -66%
          </span>
        </div>
      </div>

      {/* Titular Principal Abajo */}
      <div
        style={{
          position: "absolute",
          bottom: 118,
          left: 52,
          right: 52,
          textAlign: "center",
        }}
      >
        <div
          style={{
            fontSize: 54,
            fontWeight: 900,
            lineHeight: 1.06,
            color: "#F8FAFC",
            textShadow: "0 6px 26px rgba(0,0,0,0.95)",
          }}
        >
          NO CAIGAS EN LA
          <br />
          <span style={{ color: PSICO_BRAND.accentAmber }}>PRESIÓN DE GRUPO</span>
        </div>
        <div
          style={{
            marginTop: 22,
            display: "inline-block",
            padding: "12px 26px",
            borderRadius: 999,
            background: "rgba(56,189,248,0.18)",
            border: `2px solid ${PSICO_BRAND.accentCyan}`,
            color: "#E0F2FE",
            fontSize: 23,
            fontWeight: 800,
            letterSpacing: 1.8,
          }}
        >
          ANOTA · RESPIRA 3S · ABRE LA GRIETA
        </div>
      </div>
    </AbsoluteFill>
  );
};
