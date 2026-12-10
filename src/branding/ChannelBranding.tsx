import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";

export const PSICO_BRAND = {
  name: "PSICOMISTERIO",
  handle: "@PsicoMisterio",
  tagline: "EXPEDIENTES DE LA MENTE HUMANA",
  subline: "PSICOLOGÍA REAL • SESGOS • EXPERIMENTOS EN 3D",
  accentCyan: "#38BDF8",
  accentAmber: "#F59E0B",
  accentRed: "#EF4444",
  bgDark: "#070B14",
};

// ==============================================================================
// 1. FOTO DE PERFIL (800 x 800) — YouTube, Facebook, TikTok, Instagram
// ==============================================================================
export const PsicoAvatar: React.FC = () => {
  return (
    <AbsoluteFill
      style={{
        backgroundColor: PSICO_BRAND.bgDark,
        fontFamily: "'Montserrat', 'Segoe UI', 'Arial Black', sans-serif",
        overflow: "hidden",
      }}
    >
      <Img
        src={staticFile("renders/branding_hero_square.png")}
        style={{
          width: "100%",
          height: "100%",
          objectFit: "cover",
          transform: "scale(1.06)",
        }}
      />
      {/* Viñeta circular noir para recorte perfecto */}
      <AbsoluteFill
        style={{
          background:
            "radial-gradient(circle at 50% 42%, rgba(7,11,20,0.05) 36%, rgba(7,11,20,0.68) 76%, rgba(7,11,20,0.94) 100%)",
        }}
      />
      {/* Anillo clinico sutil */}
      <svg
        width="800"
        height="800"
        viewBox="0 0 800 800"
        style={{ position: "absolute", inset: 0 }}
      >
        <circle
          cx="400"
          cy="400"
          r="356"
          fill="none"
          stroke={PSICO_BRAND.accentCyan}
          strokeWidth="6"
          opacity="0.72"
          strokeDasharray="140 24 40 24"
        />
        <circle
          cx="400"
          cy="400"
          r="342"
          fill="none"
          stroke={PSICO_BRAND.accentAmber}
          strokeWidth="2.5"
          opacity="0.45"
        />
      </svg>

      {/* Monograma / Nombre en la base limpia para miniatura circular */}
      <div
        style={{
          position: "absolute",
          bottom: 72,
          left: 0,
          right: 0,
          display: "flex",
          flexDirection: "column",
          alignItems: "center",
          gap: 6,
        }}
      >
        <div
          style={{
            padding: "8px 26px",
            borderRadius: 999,
            background: "rgba(7, 11, 20, 0.86)",
            border: `2px solid ${PSICO_BRAND.accentCyan}`,
            boxShadow: "0 0 28px rgba(56,189,248,0.35)",
          }}
        >
          <span
            style={{
              fontSize: 44,
              fontWeight: 900,
              letterSpacing: 3,
              color: "#F8FAFC",
            }}
          >
            PSICO
          </span>
          <span
            style={{
              fontSize: 44,
              fontWeight: 900,
              letterSpacing: 3,
              color: PSICO_BRAND.accentAmber,
            }}
          >
            MISTERIO
          </span>
        </div>
      </div>
    </AbsoluteFill>
  );
};

// ==============================================================================
// 2. BANNER YOUTUBE (2560 x 1440) — Zona segura movil 1546 x 423 respetada
// ==============================================================================
export const PsicoBannerYT: React.FC = () => {
  return (
    <AbsoluteFill
      style={{
        backgroundColor: PSICO_BRAND.bgDark,
        fontFamily: "'Montserrat', 'Segoe UI', 'Arial Black', sans-serif",
        overflow: "hidden",
      }}
    >
      <Img
        src={staticFile("renders/branding_hero_wide.png")}
        style={{
          width: "100%",
          height: "100%",
          objectFit: "cover",
          filter: "brightness(0.72) contrast(1.12)",
        }}
      />
      {/* Degradado cinematografico para legibilidad brutal en zona segura */}
      <AbsoluteFill
        style={{
          background:
            "linear-gradient(90deg, rgba(7,11,20,0.92) 0%, rgba(7,11,20,0.72) 48%, rgba(7,11,20,0.45) 75%, rgba(7,11,20,0.88) 100%)",
        }}
      />
      {/* Lineas de expediente sutiles */}
      <div
        style={{
          position: "absolute",
          top: 510,
          left: 507,
          width: 1546,
          height: 423,
          display: "flex",
          flexDirection: "column",
          justifyContent: "center",
          alignItems: "center",
          textAlign: "center",
          gap: 16,
        }}
      >
        <div
          style={{
            display: "inline-flex",
            alignItems: "center",
            gap: 14,
            padding: "8px 24px",
            borderRadius: 6,
            background: "rgba(56,189,248,0.14)",
            border: `1.5px solid ${PSICO_BRAND.accentCyan}`,
          }}
        >
          <span
            style={{
              width: 12,
              height: 12,
              borderRadius: "50%",
              backgroundColor: PSICO_BRAND.accentRed,
              boxShadow: "0 0 12px #EF4444",
            }}
          />
          <span
            style={{
              fontSize: 26,
              fontWeight: 800,
              letterSpacing: 6,
              color: PSICO_BRAND.accentCyan,
            }}
          >
            {PSICO_BRAND.tagline}
          </span>
        </div>

        <div
          style={{
            fontSize: 124,
            fontWeight: 900,
            letterSpacing: 7,
            lineHeight: 1.0,
            textShadow: "0 10px 36px rgba(0,0,0,0.85)",
          }}
        >
          <span style={{ color: "#F8FAFC" }}>PSICO</span>
          <span style={{ color: PSICO_BRAND.accentAmber }}>MISTERIO</span>
        </div>

        <div
          style={{
            fontSize: 30,
            fontWeight: 700,
            letterSpacing: 4,
            color: "#CBD5E1",
          }}
        >
          {PSICO_BRAND.subline}
        </div>
      </div>
    </AbsoluteFill>
  );
};

// ==============================================================================
// 3. PORTADA FACEBOOK RETINA (1640 x 624)
// ==============================================================================
export const PsicoPortadaFB: React.FC = () => {
  return (
    <AbsoluteFill
      style={{
        backgroundColor: PSICO_BRAND.bgDark,
        fontFamily: "'Montserrat', 'Segoe UI', 'Arial Black', sans-serif",
        overflow: "hidden",
      }}
    >
      <Img
        src={staticFile("renders/branding_hero_wide.png")}
        style={{
          width: "100%",
          height: "100%",
          objectFit: "cover",
          objectPosition: "65% 45%",
          filter: "brightness(0.76) contrast(1.12)",
        }}
      />
      <AbsoluteFill
        style={{
          background:
            "linear-gradient(90deg, rgba(7,11,20,0.94) 0%, rgba(7,11,20,0.78) 52%, rgba(7,11,20,0.30) 100%)",
        }}
      />
      <div
        style={{
          position: "absolute",
          inset: 0,
          display: "flex",
          flexDirection: "column",
          justifyContent: "center",
          alignItems: "flex-start",
          paddingLeft: 130,
          gap: 14,
        }}
      >
        <div
          style={{
            padding: "6px 18px",
            borderRadius: 6,
            background: "rgba(56,189,248,0.16)",
            border: `1.5px solid ${PSICO_BRAND.accentCyan}`,
            fontSize: 20,
            fontWeight: 800,
            letterSpacing: 4,
            color: PSICO_BRAND.accentCyan,
          }}
        >
          EXPEDIENTES DE LA MENTE • 3D
        </div>
        <div
          style={{
            fontSize: 94,
            fontWeight: 900,
            letterSpacing: 4,
            lineHeight: 1.0,
            textShadow: "0 8px 28px rgba(0,0,0,0.8)",
          }}
        >
          <span style={{ color: "#F8FAFC" }}>PSICO</span>
          <span style={{ color: PSICO_BRAND.accentAmber }}>MISTERIO</span>
        </div>
        <div
          style={{
            fontSize: 24,
            fontWeight: 600,
            letterSpacing: 2,
            color: "#CBD5E1",
            maxWidth: 820,
          }}
        >
          Experimentos · Sesgos · Psicología Oscura · Neurociencia Cotidiana
        </div>
      </div>
    </AbsoluteFill>
  );
};

// ==============================================================================
// 4. MARCA DE AGUA YOUTUBE (150 x 150 transparente)
// ==============================================================================
export const PsicoWatermark: React.FC = () => {
  return (
    <AbsoluteFill
      style={{
        backgroundColor: "transparent",
        display: "flex",
        justifyContent: "center",
        alignItems: "center",
        fontFamily: "'Montserrat', 'Segoe UI', 'Arial Black', sans-serif",
      }}
    >
      <div
        style={{
          width: 134,
          height: 134,
          borderRadius: 28,
          background: "rgba(7, 11, 20, 0.88)",
          border: `4px solid ${PSICO_BRAND.accentAmber}`,
          display: "flex",
          flexDirection: "column",
          justifyContent: "center",
          alignItems: "center",
          boxShadow: "0 6px 20px rgba(0,0,0,0.5)",
        }}
      >
        <span style={{ fontSize: 56, fontWeight: 900, lineHeight: 1, color: "#F8FAFC" }}>
          P<span style={{ color: PSICO_BRAND.accentAmber }}>M</span>
        </span>
        <span
          style={{
            fontSize: 13,
            fontWeight: 800,
            letterSpacing: 2,
            color: PSICO_BRAND.accentCyan,
            marginTop: 4,
          }}
        >
          3D
        </span>
      </div>
    </AbsoluteFill>
  );
};
