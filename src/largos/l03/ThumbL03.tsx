import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { PSICO_BRAND } from "../../branding/ChannelBranding";

/**
 * Miniatura 16:9 (1280x720) de MAXIMO CTR para YouTube — Video Largo L-03.
 * REGLA CTR APLICADA: NO repite el titulo ("7 bugs de tu cerebro que sabotean tus decisiones").
 * Usa contraste ultracorto (2-3 palabras: "TU MENTE / TE ENGAÑA") a la izquierda +
 * cerebro 3D Noir rodeado de 7 nodos rojos de alerta y figura 3D a la derecha.
 */
export const ThumbL03: React.FC = () => {
  return (
    <AbsoluteFill
      style={{
        backgroundColor: PSICO_BRAND.bgDark,
        fontFamily: "'Montserrat', 'Segoe UI', 'Arial Black', sans-serif",
        overflow: "hidden",
      }}
    >
      <Img
        src={staticFile("renders/l03/thumb_raw_16x9.png")}
        style={{
          width: "100%",
          height: "100%",
          objectFit: "cover",
          filter: "contrast(1.12) saturate(1.15)",
        }}
      />

      {/* Degradado izquierdo para contraste brutal en feed movil */}
      <AbsoluteFill
        style={{
          background:
            "linear-gradient(90deg, rgba(6,10,20,0.95) 0%, rgba(6,10,20,0.78) 42%, rgba(6,10,20,0.08) 74%, rgba(6,10,20,0.22) 100%)",
        }}
      />

      {/* Pill superior izquierdo (contraste, sin "Expediente #03" para trafico frio) */}
      <div
        style={{
          position: "absolute",
          top: 38,
          left: 46,
          display: "inline-flex",
          alignItems: "center",
          gap: 10,
          padding: "8px 18px",
          borderRadius: 8,
          background: "rgba(239,68,68,0.18)",
          border: `2px solid ${PSICO_BRAND.accentRed}`,
          color: "#FECACA",
          fontSize: 21,
          fontWeight: 900,
          letterSpacing: 2.6,
        }}
      >
        <div
          style={{
            width: 11,
            height: 11,
            borderRadius: "50%",
            backgroundColor: PSICO_BRAND.accentRed,
            boxShadow: `0 0 12px ${PSICO_BRAND.accentRed}`,
          }}
        />
        PSICOLOGÍA · ERRORES OCULTOS
      </div>

      {/* Marca discreta arriba derecha */}
      <div
        style={{
          position: "absolute",
          top: 40,
          right: 44,
          fontSize: 21,
          fontWeight: 900,
          letterSpacing: 2,
          textShadow: "0 2px 12px rgba(0,0,0,0.9)",
        }}
      >
        <span style={{ color: "#F8FAFC" }}>PSICO</span>
        <span style={{ color: PSICO_BRAND.accentAmber }}>MISTERIO</span>
      </div>

      {/* Bloque principal izquierdo: 2 ideas de alto impacto sin repetir el titulo */}
      <div
        style={{
          position: "absolute",
          top: 132,
          left: 46,
          width: 600,
        }}
      >
        <div
          style={{
            fontSize: 88,
            fontWeight: 900,
            lineHeight: 0.96,
            color: "#F8FAFC",
            textShadow: "0 8px 28px rgba(0,0,0,0.95)",
          }}
        >
          TU MENTE
        </div>
        <div
          style={{
            marginTop: 6,
            fontSize: 98,
            fontWeight: 900,
            lineHeight: 0.96,
            color: PSICO_BRAND.accentRed,
            textShadow: "0 10px 36px rgba(239,68,68,0.68)",
          }}
        >
          TE ENGAÑA
        </div>

        {/* Barra visual de contraste (Sistema 1 vs Sistema 2) */}
        <div
          style={{
            marginTop: 34,
            display: "inline-flex",
            alignItems: "center",
            gap: 18,
            padding: "16px 24px",
            borderRadius: 14,
            background: "rgba(15, 23, 42, 0.90)",
            border: `2px solid ${PSICO_BRAND.accentAmber}`,
            boxShadow: "0 12px 30px rgba(0,0,0,0.75)",
          }}
        >
          <div style={{ display: "flex", flexDirection: "column" }}>
            <span style={{ fontSize: 15, fontWeight: 800, letterSpacing: 2.2, color: "#94A3B8" }}>
              DECISIONES AL DÍA
            </span>
            <span style={{ fontSize: 40, fontWeight: 900, color: PSICO_BRAND.accentAmber, lineHeight: 1.05 }}>
              35,000
            </span>
          </div>
          <div style={{ width: 2, height: 54, background: "rgba(148,163,184,0.35)" }} />
          <div style={{ display: "flex", flexDirection: "column" }}>
            <span style={{ fontSize: 15, fontWeight: 800, letterSpacing: 2.2, color: "#94A3B8" }}>
              EN PILOTO AUTOMÁTICO
            </span>
            <span style={{ fontSize: 40, fontWeight: 900, color: PSICO_BRAND.accentCyan, lineHeight: 1.05 }}>
              ~95%
            </span>
          </div>
        </div>
      </div>
    </AbsoluteFill>
  );
};
