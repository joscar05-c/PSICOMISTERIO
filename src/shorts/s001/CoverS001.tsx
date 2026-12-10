import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { PSICO_BRAND } from "../../branding/ChannelBranding";

/**
 * Portada vertical 9:16 (1080x1920) de alto CTR para Short/Reel S-001 (Milgram 1% vs 65%).
 */
export const CoverS001: React.FC = () => {
  return (
    <AbsoluteFill
      style={{
        backgroundColor: PSICO_BRAND.bgDark,
        fontFamily: "'Montserrat', 'Segoe UI', 'Arial Black', sans-serif",
        overflow: "hidden",
      }}
    >
      <Img
        src={staticFile("renders/s001/cover_raw_9x16.png")}
        style={{
          width: "100%",
          height: "100%",
          objectFit: "cover",
          filter: "contrast(1.08) saturate(1.12)",
        }}
      />

      {/* Degradados Noir de alto contraste para lectura instantanea en feed movil */}
      <AbsoluteFill
        style={{
          background:
            "linear-gradient(180deg, rgba(6,10,18,0.92) 0%, rgba(6,10,18,0.40) 24%, rgba(6,10,18,0.08) 52%, rgba(6,10,18,0.88) 78%, rgba(6,10,18,0.98) 100%)",
        }}
      />

      {/* Encabezado Expediente */}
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

      {/* Comparativa gigante 1% vs 65% arriba */}
      <div
        style={{
          position: "absolute",
          top: 190,
          left: 56,
          right: 56,
          display: "flex",
          justifyContent: "center",
          alignItems: "baseline",
          gap: 28,
        }}
      >
        <div style={{ textAlign: "center" }}>
          <div style={{ fontSize: 22, fontWeight: 800, color: "#94A3B8", letterSpacing: 2 }}>
            JURARON
          </div>
          <div
            style={{
              fontSize: 96,
              fontWeight: 900,
              color: PSICO_BRAND.accentCyan,
              lineHeight: 0.95,
              textShadow: "0 8px 26px rgba(56,189,248,0.45)",
            }}
          >
            &lt;1%
          </div>
        </div>
        <div style={{ fontSize: 44, fontWeight: 900, color: "#64748B" }}>VS</div>
        <div style={{ textAlign: "center" }}>
          <div style={{ fontSize: 22, fontWeight: 800, color: "#FCA5A5", letterSpacing: 2 }}>
            LLEGARON AL FINAL
          </div>
          <div
            style={{
              fontSize: 112,
              fontWeight: 900,
              color: PSICO_BRAND.accentRed,
              lineHeight: 0.95,
              textShadow: "0 8px 32px rgba(239,68,68,0.55)",
            }}
          >
            65%
          </div>
        </div>
      </div>

      {/* Titular Inferior de Impacto */}
      <div
        style={{
          position: "absolute",
          bottom: 130,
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
            fontSize: 64,
            fontWeight: 900,
            lineHeight: 1.08,
            color: "#F8FAFC",
            textTransform: "uppercase",
            textShadow: "0 8px 28px rgba(0,0,0,0.92)",
          }}
        >
          450 VOLTIOS SOLO POR UNA{" "}
          <span style={{ color: PSICO_BRAND.accentAmber }}>BATA BLANCA</span>
        </div>

        <div
          style={{
            alignSelf: "center",
            padding: "12px 28px",
            borderRadius: 999,
            background: "rgba(239,68,68,0.22)",
            border: `2px solid ${PSICO_BRAND.accentRed}`,
            color: "#FECACA",
            fontSize: 28,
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
