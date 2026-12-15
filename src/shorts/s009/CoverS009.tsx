import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { PSICO_BRAND } from "../../branding/ChannelBranding";

/**
 * Portada vertical 9:16 (1080x1920) de alto CTR para Short/Reel S-009
 * (Influencia Normativa vs. Informativa — Asch 1951).
 */
export const CoverS009: React.FC = () => {
  return (
    <AbsoluteFill
      style={{
        backgroundColor: PSICO_BRAND.bgDark,
        fontFamily: "'Montserrat', 'Segoe UI', 'Arial Black', sans-serif",
        overflow: "hidden",
      }}
    >
      <Img
        src={staticFile("renders/s009/cover_raw_9x16.png")}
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

      {/* Contraste Superior: INFORMATIVA VS NORMATIVA */}
      <div
        style={{
          position: "absolute",
          top: 132,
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
          LOS 2 MOTORES DE LA CONFORMIDAD
        </div>
        <div
          style={{
            display: "flex",
            justifyContent: "center",
            alignItems: "center",
            gap: 18,
            marginTop: 10,
          }}
        >
          <span
            style={{
              fontSize: 44,
              fontWeight: 900,
              color: PSICO_BRAND.accentCyan,
              textShadow: "0 6px 26px rgba(56,189,248,0.6)",
            }}
          >
            VERDAD
          </span>
          <span style={{ fontSize: 32, fontWeight: 900, color: PSICO_BRAND.accentAmber }}>VS</span>
          <span
            style={{
              fontSize: 44,
              fontWeight: 900,
              color: PSICO_BRAND.accentRed,
              textShadow: "0 6px 26px rgba(239,68,68,0.62)",
            }}
          >
            MIEDO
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
            lineHeight: 1.07,
            color: "#F8FAFC",
            textShadow: "0 6px 26px rgba(0,0,0,0.95)",
          }}
        >
          ¿DUDAS DE TUS OJOS
          <br />
          <span style={{ color: PSICO_BRAND.accentAmber }}>O TEMES QUEDAR MAL?</span>
        </div>
        <div
          style={{
            marginTop: 22,
            display: "inline-block",
            padding: "12px 26px",
            borderRadius: 999,
            background: "rgba(239,68,68,0.18)",
            border: `2px solid ${PSICO_BRAND.accentRed}`,
            color: "#FEE2E2",
            fontSize: 23,
            fontWeight: 800,
            letterSpacing: 1.8,
          }}
        >
          INFLUENCIA NORMATIVA VS. INFORMATIVA
        </div>
      </div>
    </AbsoluteFill>
  );
};
