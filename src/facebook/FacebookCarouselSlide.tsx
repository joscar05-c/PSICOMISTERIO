import React from "react";
import { AbsoluteFill, Img, staticFile } from "remotion";
import { PSICO_BRAND } from "../branding/ChannelBranding";

export type AccentKind = "amber" | "cyan" | "red" | "emerald";

export type FacebookCarouselSlideProps = {
  slideNumber: number;
  totalSlides: number;
  badgeText: string;
  accent: AccentKind;
  headlineTop: string;
  headlineHighlight: string;
  bodyText?: string;
  workExampleLabel?: string;
  workExampleText?: string;
  footerCtaText: string;
  isCover?: boolean;
  isFinalDebate?: boolean;
  imageStaticPath: string;
  imageObjectPosition?: string;
};

const ACCENT_COLORS: Record<AccentKind, string> = {
  amber: PSICO_BRAND.accentAmber,
  cyan: PSICO_BRAND.accentCyan,
  red: PSICO_BRAND.accentRed,
  emerald: "#10B981",
};

/**
 * Plantilla editorial cinematografica para Carruseles 4:5 (1080x1350) en Facebook.
 * Combina fotografia hiperrealista Noir + tipografia de alto contraste + barra de progreso de laminas.
 */
export const FacebookCarouselSlide: React.FC<FacebookCarouselSlideProps> = ({
  slideNumber,
  totalSlides,
  badgeText,
  accent,
  headlineTop,
  headlineHighlight,
  bodyText,
  workExampleLabel,
  workExampleText,
  footerCtaText,
  isCover = false,
  isFinalDebate = false,
  imageStaticPath,
  imageObjectPosition = "50% 50%",
}) => {
  const accentColor = ACCENT_COLORS[accent];

  return (
    <AbsoluteFill
      style={{
        backgroundColor: PSICO_BRAND.bgDark,
        fontFamily: "'Montserrat', 'Segoe UI', 'Arial Black', sans-serif",
        overflow: "hidden",
      }}
    >
      {/* Fotografia realista cinematografica de fondo */}
      <Img
        src={staticFile(imageStaticPath)}
        style={{
          width: "100%",
          height: "100%",
          objectFit: "cover",
          objectPosition: imageObjectPosition,
          filter: "contrast(1.06) saturate(1.04)",
        }}
      />

      {/* Degradado Noir superior e inferior para maxima legibilidad sin tapar la escena central */}
      <AbsoluteFill
        style={{
          background: isCover
            ? "linear-gradient(180deg, rgba(6,10,18,0.88) 0%, rgba(6,10,18,0.22) 24%, rgba(6,10,18,0.10) 52%, rgba(6,10,18,0.88) 76%, rgba(6,10,18,0.98) 100%)"
            : "linear-gradient(180deg, rgba(6,10,18,0.86) 0%, rgba(6,10,18,0.16) 22%, rgba(6,10,18,0.08) 44%, rgba(6,10,18,0.84) 64%, rgba(6,10,18,0.98) 100%)",
        }}
      />

      {/* Header Superior */}
      <div
        style={{
          position: "absolute",
          top: 42,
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
            padding: "9px 18px",
            borderRadius: 8,
            background: "rgba(9, 14, 26, 0.78)",
            border: `2px solid ${accentColor}`,
          }}
        >
          <div
            style={{
              width: 10,
              height: 10,
              borderRadius: "50%",
              backgroundColor: accentColor,
              boxShadow: `0 0 12px ${accentColor}`,
            }}
          />
          <span
            style={{
              color: "#F8FAFC",
              fontSize: 20,
              fontWeight: 800,
              letterSpacing: 2.2,
              textTransform: "uppercase",
            }}
          >
            {badgeText}
          </span>
        </div>

        <div style={{ display: "flex", alignItems: "center", gap: 16 }}>
          <div style={{ fontSize: 22, fontWeight: 900, letterSpacing: 2 }}>
            <span style={{ color: "#F8FAFC" }}>PSICO</span>
            <span style={{ color: PSICO_BRAND.accentAmber }}>MISTERIO</span>
          </div>
          <div
            style={{
              padding: "6px 14px",
              borderRadius: 999,
              background: "rgba(15, 23, 42, 0.85)",
              border: "1.5px solid rgba(148,163,184,0.45)",
              color: "#E2E8F0",
              fontSize: 19,
              fontWeight: 800,
              letterSpacing: 1.5,
            }}
          >
            {String(slideNumber).padStart(2, "0")}/{String(totalSlides).padStart(2, "0")}
          </div>
        </div>
      </div>

      {/* Bloque Editorial Inferior */}
      <div
        style={{
          position: "absolute",
          bottom: 46,
          left: 52,
          right: 52,
          display: "flex",
          flexDirection: "column",
          gap: isCover ? 22 : 16,
        }}
      >
        {/* Titular principal */}
        <div
          style={{
            fontSize: isCover ? 56 : 44,
            fontWeight: 900,
            lineHeight: 1.09,
            color: "#F8FAFC",
            textTransform: "uppercase",
            textShadow: "0 6px 24px rgba(0,0,0,0.92)",
          }}
        >
          {headlineTop}{" "}
          <span style={{ color: accentColor }}>{headlineHighlight}</span>
        </div>

        {/* Explicacion psicologica concisa (laminas 2..5) */}
        {bodyText && (
          <div
            style={{
              fontSize: 27,
              fontWeight: 600,
              lineHeight: 1.36,
              color: "#E2E8F0",
              textShadow: "0 2px 12px rgba(0,0,0,0.9)",
            }}
          >
            {bodyText}
          </div>
        )}

        {/* Ejemplo cotidiano en la oficina (laminas 2..4) */}
        {workExampleText && (
          <div
            style={{
              padding: "16px 22px",
              borderRadius: 12,
              background: "rgba(15, 23, 42, 0.88)",
              borderLeft: `6px solid ${accentColor}`,
              display: "flex",
              flexDirection: "column",
              gap: 4,
            }}
          >
            <div
              style={{
                fontSize: 17,
                fontWeight: 900,
                letterSpacing: 2.2,
                color: accentColor,
                textTransform: "uppercase",
              }}
            >
              {workExampleLabel ?? "EN TU TRABAJO HOY"}
            </div>
            <div
              style={{
                fontSize: 25,
                fontWeight: 700,
                lineHeight: 1.32,
                color: "#F1F5F9",
              }}
            >
              {workExampleText}
            </div>
          </div>
        )}

        {/* Pie: CTA deslizar / pregunta debate final + puntos de carrusel */}
        <div
          style={{
            display: "flex",
            justifyContent: "space-between",
            alignItems: "center",
            marginTop: 6,
            padding: isFinalDebate ? "18px 24px" : "14px 20px",
            borderRadius: 12,
            background: isFinalDebate
              ? "rgba(239, 68, 68, 0.18)"
              : isCover
                ? "rgba(245, 158, 11, 0.16)"
                : "rgba(15, 23, 42, 0.72)",
            border: isFinalDebate
              ? `2px solid ${PSICO_BRAND.accentRed}`
              : isCover
                ? `2px solid ${PSICO_BRAND.accentAmber}`
                : "1px solid rgba(148,163,184,0.25)",
          }}
        >
          <div
            style={{
              fontSize: isFinalDebate ? 25 : 22,
              fontWeight: 800,
              lineHeight: 1.28,
              color: isFinalDebate ? "#FEE2E2" : isCover ? "#FEF3C7" : "#CBD5E1",
              maxWidth: isFinalDebate ? "100%" : "78%",
            }}
          >
            {footerCtaText}
          </div>

          {!isFinalDebate && (
            <div style={{ display: "flex", alignItems: "center", gap: 8 }}>
              {Array.from({ length: totalSlides }).map((_, idx) => {
                const active = idx + 1 === slideNumber;
                return (
                  <div
                    key={idx}
                    style={{
                      width: active ? 28 : 10,
                      height: 10,
                      borderRadius: 999,
                      backgroundColor: active ? accentColor : "rgba(148,163,184,0.35)",
                    }}
                  />
                );
              })}
            </div>
          )}
        </div>
      </div>
    </AbsoluteFill>
  );
};
