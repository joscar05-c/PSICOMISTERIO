import React from "react";
import {
  AbsoluteFill,
  Audio,
  OffthreadVideo,
  Sequence,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { PSICO_BRAND } from "../../branding/ChannelBranding";
import { TimedWord, WordByWordCaptions } from "../../shared/WordByWordCaptions";
import manifest from "./s002_manifest.json";

export interface S002Shot {
  id: string;
  act: number;
  text: string;
  startSec: number;
  endSec: number;
  durSec: number;
  blenderFrames24: number;
  remotionStartFrame: number;
  remotionDurFrames: number;
  videoStaticPath: string;
  hudTag: string;
  hudMetric: {
    label: string;
    value: string;
    color: "amber" | "cyan" | "red";
  };
  sfx: Array<{
    file: string;
    triggerSec: number;
    triggerFrame30: number;
    volume: number;
  }>;
}

const ACCENT_MAP: Record<string, string> = {
  amber: PSICO_BRAND.accentAmber,
  cyan: PSICO_BRAND.accentCyan,
  red: PSICO_BRAND.accentRed,
};

const ShotClip: React.FC<{ shot: S002Shot }> = ({ shot }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const isLoopOpen = shot.id === "01_hook_loop_open";
  const isLoopClose = shot.id === "14_cierre_loop_close";

  // Escala calibrada para costura exacta del bucle:
  // Shot 14 cierra en 1.000 == Shot 01 abre en 1.000 (cero salto de encuadre!)
  const scale = isLoopOpen
    ? interpolate(frame, [0, shot.remotionDurFrames], [1.0, 1.03], { extrapolateRight: "clamp" })
    : isLoopClose
      ? interpolate(frame, [0, Math.max(1, shot.remotionDurFrames - 4)], [1.025, 1.0], { extrapolateRight: "clamp" })
      : interpolate(frame, [0, shot.remotionDurFrames], [1.015, 1.045], { extrapolateRight: "clamp" });

  // Cero destello en frame 0 del plano 01 para que el reinicio del bucle sea invisible
  const flashOpacity = isLoopOpen
    ? 0
    : interpolate(frame, [0, 3], [0.20, 0], { extrapolateRight: "clamp" });

  const hudSpring = spring({
    frame,
    fps,
    config: { damping: 18, stiffness: 220, mass: 0.7 },
  });
  const hudOpacity = isLoopOpen
    ? 1
    : isLoopClose
      ? interpolate(
          frame,
          [0, 6, Math.max(8, shot.remotionDurFrames - 12), Math.max(9, shot.remotionDurFrames - 2)],
          [0, 1, 1, 0],
          { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
        )
      : hudSpring;
  const hudY = isLoopOpen ? 0 : (1 - hudSpring) * -14;

  const metricColor = ACCENT_MAP[shot.hudMetric.color] ?? PSICO_BRAND.accentAmber;

  // CTA hacia L-01 visible en la primera mitad del plano 14 y se desvanece suavemente antes de cerrar el bucle
  const ctaOpacity = isLoopClose
    ? interpolate(
        frame,
        [4, 14, Math.max(18, shot.remotionDurFrames - 16), Math.max(20, shot.remotionDurFrames - 6)],
        [0, 1, 1, 0],
        { extrapolateLeft: "clamp", extrapolateRight: "clamp" }
      )
    : 0;

  return (
    <AbsoluteFill style={{ backgroundColor: PSICO_BRAND.bgDark, overflow: "hidden" }}>
      <OffthreadVideo
        src={staticFile(shot.videoStaticPath)}
        muted
        style={{
          width: "100%",
          height: "100%",
          objectFit: "cover",
          transform: `scale(${scale})`,
          filter: "contrast(1.06) saturate(1.08)",
        }}
      />

      {/* Vignette cinematografica Noir + degradado seguro solo en bordes */}
      <AbsoluteFill
        style={{
          background:
            "radial-gradient(circle at 50% 44%, rgba(7,11,20,0) 46%, rgba(5,8,15,0.68) 100%)",
          pointerEvents: "none",
        }}
      />
      <AbsoluteFill
        style={{
          background:
            "linear-gradient(180deg, rgba(7,11,20,0.72) 0%, rgba(7,11,20,0.10) 18%, rgba(7,11,20,0.0) 56%, rgba(7,11,20,0.62) 76%, rgba(7,11,20,0.88) 100%)",
          pointerEvents: "none",
        }}
      />

      {flashOpacity > 0.01 && (
        <AbsoluteFill
          style={{
            backgroundColor: metricColor,
            opacity: flashOpacity,
            mixBlendMode: "screen",
            pointerEvents: "none",
          }}
        />
      )}

      {/* Micro-HUD Superior Minimalista */}
      <div
        style={{
          position: "absolute",
          top: 92,
          left: 44,
          right: 44,
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
          fontFamily: "'Montserrat', 'Segoe UI', sans-serif",
          pointerEvents: "none",
        }}
      >
        <div
          style={{
            display: "flex",
            alignItems: "center",
            gap: 10,
            padding: "8px 16px",
            borderRadius: 8,
            background: "rgba(9, 14, 26, 0.72)",
            border: `1.5px solid ${metricColor}`,
            backdropFilter: "blur(6px)",
            opacity: isLoopClose ? Math.max(0.25, hudOpacity) : 1,
          }}
        >
          <div
            style={{
              width: 10,
              height: 10,
              borderRadius: "50%",
              backgroundColor: metricColor,
              boxShadow: `0 0 12px ${metricColor}`,
            }}
          />
          <span
            style={{
              color: "#E2E8F0",
              fontSize: 20,
              fontWeight: 800,
              letterSpacing: 2.2,
              textTransform: "uppercase",
            }}
          >
            {shot.hudTag}
          </span>
        </div>

        <div
          style={{
            fontSize: 20,
            fontWeight: 900,
            letterSpacing: 2,
            opacity: 0.88,
            textShadow: "0 2px 10px rgba(0,0,0,0.8)",
          }}
        >
          <span style={{ color: "#F8FAFC" }}>PSICO</span>
          <span style={{ color: PSICO_BRAND.accentAmber }}>MISTERIO</span>
        </div>
      </div>

      {/* Dato Clinico Puntual */}
      <div
        style={{
          position: "absolute",
          top: 168,
          left: 44,
          transform: `translateY(${hudY}px)`,
          opacity: hudOpacity,
          padding: "10px 18px",
          borderRadius: 10,
          background: "rgba(7, 11, 20, 0.76)",
          borderLeft: `5px solid ${metricColor}`,
          fontFamily: "'Montserrat', 'Segoe UI', sans-serif",
          pointerEvents: "none",
        }}
      >
        <div
          style={{
            fontSize: 16,
            fontWeight: 700,
            letterSpacing: 2,
            color: "#94A3B8",
            textTransform: "uppercase",
          }}
        >
          {shot.hudMetric.label}
        </div>
        <div
          style={{
            fontSize: 36,
            fontWeight: 900,
            color: metricColor,
            lineHeight: 1.05,
            marginTop: 2,
            textShadow: `0 0 22px ${metricColor}66`,
          }}
        >
          {shot.hudMetric.value}
        </div>
      </div>

      {/* Flecha CTA limpia hacia L-01 en el plano 14 (se desvanece antes del reinicio del bucle) */}
      {isLoopClose && ctaOpacity > 0.01 && (
        <div
          style={{
            position: "absolute",
            top: "79%",
            left: 56,
            right: 56,
            display: "flex",
            justifyContent: "center",
            opacity: ctaOpacity,
            transform: `translateY(${Math.sin(frame * 0.25) * 7}px)`,
            fontFamily: "'Montserrat', 'Segoe UI', sans-serif",
            pointerEvents: "none",
          }}
        >
          <div
            style={{
              padding: "12px 26px",
              borderRadius: 999,
              background: "rgba(245, 158, 11, 0.20)",
              border: `2px solid ${PSICO_BRAND.accentAmber}`,
              color: "#FEF3C7",
              fontSize: 24,
              fontWeight: 900,
              letterSpacing: 1.5,
              boxShadow: "0 0 24px rgba(245,158,11,0.35)",
            }}
          >
            ▼ VER DOCUMENTAL COMPLETO (EXPEDIENTE #01)
          </div>
        </div>
      )}
    </AbsoluteFill>
  );
};

export const ShortS002Frases: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const shots = manifest.shots as S002Shot[];
  const words = manifest.words as TimedWord[];
  const progressPct = Math.min(100, (frame / durationInFrames) * 100);

  return (
    <AbsoluteFill style={{ backgroundColor: PSICO_BRAND.bgDark }}>
      {shots.map((shot) => (
        <Sequence
          key={shot.id}
          from={shot.remotionStartFrame}
          durationInFrames={shot.remotionDurFrames}
          name={shot.id}
        >
          <ShotClip shot={shot} />
        </Sequence>
      ))}

      {/* Barra de progreso ultra-fina superior */}
      <div
        style={{
          position: "absolute",
          top: 0,
          left: 0,
          right: 0,
          height: 6,
          backgroundColor: "rgba(255,255,255,0.10)",
          zIndex: 40,
        }}
      >
        <div
          style={{
            width: `${progressPct}%`,
            height: "100%",
            background: `linear-gradient(90deg, ${PSICO_BRAND.accentCyan}, ${PSICO_BRAND.accentAmber}, ${PSICO_BRAND.accentRed})`,
            boxShadow: `0 0 12px ${PSICO_BRAND.accentAmber}`,
          }}
        />
      </div>

      {/* Subtitulos exactos WordBoundary en zona segura (66%) */}
      <div style={{ position: "absolute", inset: 0, zIndex: 50, pointerEvents: "none" }}>
        <WordByWordCaptions words={words} topPercent={66} maxWordsPerLine={3} />
      </div>

      {/* Audio Maestro en BUCLE: Voz es-ES-AlvaroNeural + BGM circular 0% copyright (12%) */}
      <Audio src={staticFile(manifest.audio.narration)} volume={1.0} />
      <Audio src={staticFile(manifest.audio.bgm)} volume={manifest.audio.bgmVolume} />

      {shots.flatMap((shot) =>
        shot.sfx.map((sfx, idx) => (
          <Sequence
            key={`${shot.id}-sfx-${idx}`}
            from={sfx.triggerFrame30}
            durationInFrames={60}
            name={`SFX-${shot.id}-${idx}`}
          >
            <Audio src={staticFile(sfx.file)} volume={sfx.volume} />
          </Sequence>
        ))
      )}
    </AbsoluteFill>
  );
};
