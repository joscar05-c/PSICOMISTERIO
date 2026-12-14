import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { PSICO_BRAND } from "../../branding/ChannelBranding";

/**
 * Miniatura 16:9 (1280x720) de alto CTR para YouTube — Video Largo L-02 (Experimento de Asch, 1951).
 * Composicion limpia: 75% MINTIO + Tarjeta de Lineas A/B/C a la izquierda, Heroe 3D Silla #7 iluminado a la derecha.
 */
export const ThumbL02: React.FC = () => {
  return (
    <AbsoluteFill
      style={{
        backgroundColor: PSICO_BRAND.bgDark,
        fontFamily: "'Montserrat', 'Segoe UI', 'Arial Black', sans-serif",
        overflow: "hidden",
      }}
    >
      <Img
        src={staticFile("renders/l02/thumb_raw_16x9.png")}
        style={{
          width: "100%",
          height: "100%",
          objectFit: "cover",
          filter: "contrast(1.12) saturate(1.15)",
        }}
      />

      {/* Degradado izquierdo para tipografia ultra-legible incluso en movil */}
      <AbsoluteFill
        style={{
          background:
            "linear-gradient(90deg, rgba(6,10,20,0.92) 0%, rgba(6,10,20,0.72) 44%, rgba(6,10,20,0.08) 76%, rgba(6,10,20,0.28) 100%)",
        }}
      />

      {/* Badge superior izquierdo */}
      <div
        style={{
          position: "absolute",
          top: 34,
          left: 44,
          padding: "8px 18px",
          borderRadius: 8,
          background: "rgba(56,189,248,0.18)",
          border: `2px solid ${PSICO_BRAND.accentCyan}`,
          color: PSICO_BRAND.accentCyan,
          fontSize: 22,
          fontWeight: 900,
          letterSpacing: 3,
        }}
      >
        EXPEDIENTE #02 · ASCH 1951
      </div>

      {/* Marca discreta arriba derecha */}
      <div
        style={{
          position: "absolute",
          top: 38,
          right: 44,
          fontSize: 22,
          fontWeight: 900,
          letterSpacing: 2,
          textShadow: "0 2px 12px rgba(0,0,0,0.9)",
        }}
      >
        <span style={{ color: "#F8FAFC" }}>PSICO</span>
        <span style={{ color: PSICO_BRAND.accentAmber }}>MISTERIO</span>
      </div>

      {/* Bloque principal izquierdo: Cifra 75% + Titulo corto + Tarjeta visual de lineas */}
      <div
        style={{
          position: "absolute",
          top: 108,
          left: 44,
          width: 640,
        }}
      >
        <div
          style={{
            fontSize: 136,
            fontWeight: 900,
            lineHeight: 0.92,
            color: PSICO_BRAND.accentRed,
            textShadow: "0 10px 36px rgba(239,68,68,0.65)",
          }}
        >
          75%
        </div>
        <div
          style={{
            marginTop: 4,
            fontSize: 54,
            fontWeight: 900,
            lineHeight: 1.02,
            color: "#F8FAFC",
            textShadow: "0 6px 24px rgba(0,0,0,0.95)",
          }}
        >
          NEGÓ SUS
          <br />
          <span style={{ color: PSICO_BRAND.accentAmber }}>PROPIOS OJOS</span>
        </div>

        {/* Mini tarjeta visual de las lineas A / B / C para curiosidad instantanea */}
        <div
          style={{
            marginTop: 28,
            display: "inline-flex",
            alignItems: "flex-end",
            gap: 18,
            padding: "16px 24px",
            borderRadius: 14,
            background: "rgba(15, 23, 42, 0.88)",
            border: `2px solid ${PSICO_BRAND.accentAmber}`,
            boxShadow: "0 12px 30px rgba(0,0,0,0.7)",
          }}
        >
          {/* X */}
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center", paddingRight: 16, borderRight: "2px solid rgba(148,163,184,0.35)" }}>
            <div style={{ width: 12, height: 82, backgroundColor: "#F8FAFC", borderRadius: 2 }} />
            <div style={{ marginTop: 6, fontSize: 20, fontWeight: 900, color: "#F8FAFC" }}>X</div>
          </div>
          {/* A */}
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center" }}>
            <div style={{ width: 10, height: 48, backgroundColor: "#94A3B8", borderRadius: 2 }} />
            <div style={{ marginTop: 6, fontSize: 18, fontWeight: 800, color: "#94A3B8" }}>A</div>
          </div>
          {/* B (correcta) */}
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center" }}>
            <div style={{ width: 12, height: 82, backgroundColor: PSICO_BRAND.accentCyan, borderRadius: 2, boxShadow: "0 0 14px rgba(56,189,248,0.85)" }} />
            <div style={{ marginTop: 6, fontSize: 20, fontWeight: 900, color: PSICO_BRAND.accentCyan }}>B</div>
          </div>
          {/* C (mentira del grupo) */}
          <div style={{ display: "flex", flexDirection: "column", alignItems: "center" }}>
            <div style={{ width: 12, height: 118, backgroundColor: PSICO_BRAND.accentRed, borderRadius: 2, boxShadow: "0 0 16px rgba(239,68,68,0.9)" }} />
            <div style={{ marginTop: 6, fontSize: 20, fontWeight: 900, color: PSICO_BRAND.accentRed }}>C?</div>
          </div>
        </div>
      </div>
    </AbsoluteFill>
  );
};
