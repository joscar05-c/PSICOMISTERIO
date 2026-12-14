import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { PSICO_BRAND } from "../branding/ChannelBranding";

export type FacebookVisualTestCardProps = {
  expediente: string;
  testBadge: string;
  groupClaimLabel: string;
  headlineTop: string;
  headlineHighlight: string;
  questionFooter: string;
  imageStaticPath: string;
};

/**
 * Plantilla editorial hiperrealista para Placas de Test Visual 4:5 (1080x1350) en Facebook.
 * Muestra fotografia 35mm Noir + tarjeta interactiva del Test de Asch arriba + titular + pregunta de debate abajo.
 */
export const FacebookVisualTestCard: React.FC<FacebookVisualTestCardProps> = ({
  expediente,
  testBadge,
  groupClaimLabel,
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
          filter: "contrast(1.08) saturate(1.06)",
        }}
      />

      {/* Degradados Noir superior e inferior para maxima legibilidad sin tapar rostros centrales */}
      <AbsoluteFill
        style={{
          background:
            "linear-gradient(180deg, rgba(6,10,18,0.94) 0%, rgba(6,10,18,0.72) 26%, rgba(6,10,18,0.12) 46%, rgba(6,10,18,0.14) 60%, rgba(6,10,18,0.92) 80%, rgba(6,10,18,0.99) 100%)",
        }}
      />

      {/* Header Superior */}
      <div
        style={{
          position: "absolute",
          top: 38,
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
            background: "rgba(9, 14, 26, 0.84)",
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

      {/* Tarjeta Visual Interactiva del Test de Asch (arriba, limpia y ultra-legible en movil) */}
      <div
        style={{
          position: "absolute",
          top: 112,
          left: 52,
          right: 52,
          padding: "18px 28px",
          borderRadius: 16,
          background: "rgba(10, 16, 30, 0.88)",
          border: `2px solid ${PSICO_BRAND.accentAmber}CC`,
          boxShadow: "0 16px 38px rgba(0, 0, 0, 0.72)",
          display: "flex",
          alignItems: "center",
          justifyContent: "space-between",
          gap: 24,
        }}
      >
        {/* Izquierda: Texto del reto visual */}
        <div style={{ flex: 1 }}>
          <div
            style={{
              display: "inline-block",
              padding: "5px 12px",
              borderRadius: 6,
              background: "rgba(245, 158, 11, 0.18)",
              border: `1.5px solid ${PSICO_BRAND.accentAmber}`,
              color: PSICO_BRAND.accentAmber,
              fontSize: 16,
              fontWeight: 900,
              letterSpacing: 2,
              textTransform: "uppercase",
            }}
          >
            {testBadge}
          </div>
          <div
            style={{
              marginTop: 10,
              fontSize: 28,
              fontWeight: 900,
              lineHeight: 1.18,
              color: "#F8FAFC",
            }}
          >
            ¿Cuál línea mide igual que <span style={{ color: PSICO_BRAND.accentCyan }}>X</span>?
          </div>
          <div
            style={{
              marginTop: 10,
              display: "inline-block",
              padding: "6px 14px",
              borderRadius: 8,
              background: "rgba(239, 68, 68, 0.22)",
              border: `1.5px solid ${PSICO_BRAND.accentRed}`,
              color: "#FCA5A5",
              fontSize: 18,
              fontWeight: 800,
              letterSpacing: 1.2,
            }}
          >
            {groupClaimLabel}
          </div>
        </div>

        {/* Derecha: Las 2 tarjetas clinicas de Solomon Asch (X vs A, B, C) */}
        <div style={{ display: "flex", alignItems: "flex-end", gap: 16 }}>
          {/* Tarjeta X */}
          <div
            style={{
              width: 82,
              height: 158,
              borderRadius: 10,
              background: "#F8FAFC",
              display: "flex",
              flexDirection: "column",
              alignItems: "center",
              justifyContent: "flex-end",
              paddingBottom: 10,
              boxShadow: "inset 0 0 0 2px #CBD5E1",
            }}
          >
            <div style={{ width: 10, height: 82, backgroundColor: "#0F172A", borderRadius: 2 }} />
            <div style={{ marginTop: 8, fontSize: 20, fontWeight: 900, color: "#0F172A" }}>X</div>
          </div>

          {/* Tarjeta A / B / C */}
          <div
            style={{
              width: 196,
              height: 158,
              borderRadius: 10,
              background: "#F8FAFC",
              display: "flex",
              alignItems: "flex-end",
              justifyContent: "space-around",
              padding: "0 14px 10px 14px",
              boxShadow: "inset 0 0 0 2px #CBD5E1",
            }}
          >
            <div style={{ display: "flex", flexDirection: "column", alignItems: "center" }}>
              <div style={{ width: 10, height: 48, backgroundColor: "#0F172A", borderRadius: 2 }} />
              <div style={{ marginTop: 8, fontSize: 18, fontWeight: 900, color: "#0F172A" }}>A</div>
            </div>
            <div style={{ display: "flex", flexDirection: "column", alignItems: "center" }}>
              <div
                style={{
                  width: 11,
                  height: 82,
                  backgroundColor: "#0284C7",
                  borderRadius: 2,
                  boxShadow: "0 0 12px rgba(2,132,199,0.55)",
                }}
              />
              <div style={{ marginTop: 8, fontSize: 19, fontWeight: 900, color: "#0284C7" }}>B</div>
            </div>
            <div style={{ display: "flex", flexDirection: "column", alignItems: "center" }}>
              <div
                style={{
                  width: 11,
                  height: 102,
                  backgroundColor: PSICO_BRAND.accentRed,
                  borderRadius: 2,
                  boxShadow: "0 0 14px rgba(239,68,68,0.65)",
                }}
              />
              <div style={{ marginTop: 8, fontSize: 19, fontWeight: 900, color: PSICO_BRAND.accentRed }}>C?</div>
            </div>
          </div>
        </div>
      </div>

      {/* Bloque Inferior de Impacto + Pregunta Debatible */}
      <div
        style={{
          position: "absolute",
          bottom: 46,
          left: 52,
          right: 52,
          display: "flex",
          flexDirection: "column",
          gap: 18,
        }}
      >
        <div
          style={{
            fontSize: 42,
            fontWeight: 900,
            lineHeight: 1.12,
            color: "#F8FAFC",
            textTransform: "uppercase",
            textShadow: "0 6px 24px rgba(0,0,0,0.95)",
          }}
        >
          {headlineTop}{" "}
          <span style={{ color: PSICO_BRAND.accentAmber }}>{headlineHighlight}</span>
        </div>

        <div
          style={{
            padding: "18px 24px",
            borderRadius: 12,
            background: "rgba(15, 23, 42, 0.92)",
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
