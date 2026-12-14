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
import manifest from "./s006_manifest.json";

export interface S006Shot {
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

const getMetricColor = (c: "amber" | "cyan" | "red"): string => {
  if (c === "red") return PSICO_BRAND.accentRed;
  if (c === "cyan") return PSICO_BRAND.accentCyan;
  return PSICO_BRAND.accentAmber;
};

const ShotClip: React.FC<{ shot: S006Shot }> = ({ shot }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const isLoopOpen = shot.id === "01_hook_7actores_open";
  const isLoopClose = shot.id === "14_cierre_loop_close";

  const scale = isLoopOpen
    ? interpolate(frame, [0, shot.remotionDurFrames], [1.0, 1.035], { extrapolateRight: "clamp" })
    : isLoopClose
      ? interpolate(frame, [0, Math.max(10, shot.remotionDurFrames - 10)], [1.03, 1.0], {
          extrapolateLeft: "clamp",
          extrapolateRight: "clamp",
        })
      : interpolate(frame, [0, shot.remotionDurFrames], [1.0, 1.04], { extrapolateRight: "clamp" });

  const flashOpacity =
    isLoopOpen || isLoopClose
      ? 0
      : interpolate(frame, [0, 3, 7], [0.15, 0.05, 0], { extrapolateRight: "clamp" });

  const hudSpring = spring({ frame, fps, config: { damping: 16, stiffness: 140 } });
  const hudY = interpolate(hudSpring, [0, 1], [-14, 0]);
  const hudFadeOut = isLoopClose
    ? interpolate(frame, [Math.max(10, shot.remotionDurFrames - 16), Math.max(12, shot.remotionDurFrames - 4)], [1, 0], {
        extrapolateLeft: "clamp",
        extrapolateRight: "clamp",
      })
    : 1;
  const hudOpacity = interpolate(hudSpring, [0, 1], [0, 1]) * hudFadeOut;

  const ctaOpacity = isLoopClose
    ? interpolate(frame, [6, 16, Math.max(20, shot.remotionDurFrames - 18), Math.max(22, shot.remotionDurFrames - 6)], [0, 1, 1, 0], {
        extrapolateLeft: "clamp",
        extrapolateRight: "clamp",
      })
    : 0;

  const metricColor = getMetricColor(shot.hudMetric.color);

  return (
    <AbsoluteFill style={{ backgroundColor: PSICO_BRAND.bgDark, overflow: "hidden" }}>
      <OffthreadVideo
        src={staticFile(shot.videoStaticPath)}
        style={{
          width: "100%",
          height: "100%",
          objectFit: "cover",
          transform: `scale(${scale})`,
          filter: "contrast(1.06) saturate(1.08)",
        }}
      />

      <AbsoluteFill
        style={{
          background:
            "radial-gradient(ellipse at center, rgba(0,0,0,0) 46%, rgba(5,9,18,0.68) 100%)",
          pointerEvents: "none",
        }}
      />

      {flashOpacity > 0.005 && (
        <AbsoluteFill
          style={{
            backgroundColor: "#E0F2FE",
            opacity: flashOpacity,
            pointerEvents: "none",
          }}
        />
      )}

      {/* HUD Superior Minimalista */}
      <div
        style={{
          position: "absolute",
          top: 84,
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
            borderRadius: 999,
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
            fontSize: 30,
            fontWeight: 900,
            color: metricColor,
            marginTop: 2,
            letterSpacing: 1,
          }}
        >
          {shot.hudMetric.value}
        </div>
      </div>

      {/* CTA al Video Relacionado L-02 */}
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
            ▼ VER DOCUMENTAL COMPLETO (EXPEDIENTE #02)
          </div>
        </div>
      )}
    </AbsoluteFill>
  );
};

export const ShortS006AschActores: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const shots = manifest.shots as S006Shot[];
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

      {/* Barra fina de progreso superior */}
      <div
        style={{
          position: "absolute",
          top: 0,
          left: 0,
          right: 0,
          height: 7,
          backgroundColor: "rgba(255,255,255,0.12)",
        }}
      >
        <div
          style={{
            height: "100%",
            width: `${progressPct}%`,
            background: `linear-gradient(90deg, ${PSICO_BRAND.accentCyan}, ${PSICO_BRAND.accentAmber}, ${PSICO_BRAND.accentRed})`,
          }}
        />
      </div>

      {/* Subtitulos Palabra por Palabra en Zona Segura */}
      <WordByWordCaptions words={words} maxWordsPerLine={3} topPercent={66} />

      {/* Narracion Maestra */}
      <Audio src={staticFile(manifest.audio.narration)} volume={1.0} />

      {/* BGM Dark Ambient Circular 0% Copyright */}
      <Audio src={staticFile(manifest.audio.bgm)} volume={manifest.audio.bgmVolume} />

      {/* SFX Puntuales */}
      {shots.flatMap((shot) =>
        shot.sfx.map((s, idx) => (
          <Sequence key={`${shot.id}-sfx-${idx}`} from={s.triggerFrame30} durationInFrames={60}>
            <Audio src={staticFile(s.file)} volume={s.volume * 0.45} />
          </Sequence>
        )),
      )}
    </AbsoluteFill>
  );
};
