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
import manifest from "./l03_manifest.json";

export type AccentKey = "amber" | "cyan" | "red" | "emerald";

export type ShotOverlay =
  | {
      type: "stat";
      value: string;
      label: string;
      color: AccentKey;
    }
  | {
      type: "quote";
      text: string;
      author: string;
    }
  | {
      type: "mini_test";
      title: string;
      optionA: string;
      optionB: string;
      foot: string;
    }
  | {
      type: "rule_card";
      title: string;
      leftLabel: string;
      leftText: string;
      rightLabel: string;
      rightText: string;
      color: AccentKey;
    };

export interface L03Shot {
  id: string;
  index: number;
  chapter: number;
  stage: string;
  chapterIntro: boolean;
  text: string;
  startSec: number;
  endSec: number;
  durSec: number;
  blenderFrames24: number;
  remotionStartFrame: number;
  remotionDurFrames: number;
  videoStaticPath: string;
  hudTag: string;
  overlay: ShotOverlay | null;
  sfx: Array<{
    file: string;
    offsetSec: number;
    volume: number;
  }>;
}

export interface L03Chapter {
  id: number;
  code: string;
  title: string;
  accent: AccentKey;
  startSec: number;
  ytTime: string;
}

const ACCENT_MAP: Record<AccentKey, string> = {
  amber: PSICO_BRAND.accentAmber,
  cyan: PSICO_BRAND.accentCyan,
  red: PSICO_BRAND.accentRed,
  emerald: "#10B981",
};

const StatCallout: React.FC<{
  data: Extract<ShotOverlay, { type: "stat" }>;
  progress: number;
}> = ({ data, progress }) => {
  const color = ACCENT_MAP[data.color] || PSICO_BRAND.accentAmber;
  return (
    <div
      style={{
        position: "absolute",
        bottom: 72,
        left: 72,
        maxWidth: 720,
        padding: "20px 30px",
        borderRadius: 14,
        background: "rgba(8, 13, 24, 0.84)",
        borderLeft: `6px solid ${color}`,
        backdropFilter: "blur(8px)",
        boxShadow: "0 18px 42px rgba(0,0,0,0.65)",
        fontFamily: "'Montserrat', 'Segoe UI', sans-serif",
        transform: `translateX(${(1 - progress) * -28}px)`,
        opacity: progress,
      }}
    >
      <div
        style={{
          fontSize: 58,
          fontWeight: 900,
          lineHeight: 1.0,
          color,
          letterSpacing: 1.2,
          textShadow: `0 4px 24px ${color}66`,
        }}
      >
        {data.value}
      </div>
      <div
        style={{
          marginTop: 8,
          fontSize: 20,
          fontWeight: 800,
          letterSpacing: 1.8,
          color: "#E2E8F0",
          textTransform: "uppercase",
        }}
      >
        {data.label}
      </div>
    </div>
  );
};

const QuoteBanner: React.FC<{
  data: Extract<ShotOverlay, { type: "quote" }>;
  progress: number;
}> = ({ data, progress }) => {
  return (
    <div
      style={{
        position: "absolute",
        bottom: 68,
        left: 96,
        right: 96,
        padding: "24px 36px",
        borderRadius: 16,
        background: "rgba(7, 11, 20, 0.86)",
        borderLeft: `6px solid ${PSICO_BRAND.accentAmber}`,
        backdropFilter: "blur(8px)",
        boxShadow: "0 18px 44px rgba(0,0,0,0.65)",
        fontFamily: "'Montserrat', 'Segoe UI', sans-serif",
        transform: `translateY(${(1 - progress) * 20}px)`,
        opacity: progress,
      }}
    >
      <div
        style={{
          fontSize: 30,
          fontWeight: 700,
          lineHeight: 1.32,
          color: "#F8FAFC",
          fontStyle: "italic",
        }}
      >
        {data.text}
      </div>
      <div
        style={{
          marginTop: 10,
          fontSize: 17,
          fontWeight: 800,
          letterSpacing: 2.4,
          color: PSICO_BRAND.accentAmber,
          textTransform: "uppercase",
        }}
      >
        — {data.author}
      </div>
    </div>
  );
};

const MiniTestCard: React.FC<{
  data: Extract<ShotOverlay, { type: "mini_test" }>;
  progress: number;
}> = ({ data, progress }) => {
  return (
    <div
      style={{
        position: "absolute",
        bottom: 66,
        right: 68,
        width: 640,
        padding: "22px 28px",
        borderRadius: 16,
        background: "rgba(8, 13, 24, 0.88)",
        border: `1.5px solid rgba(245, 158, 11, 0.65)`,
        backdropFilter: "blur(8px)",
        boxShadow: "0 18px 44px rgba(0, 0, 0, 0.72)",
        fontFamily: "'Montserrat', 'Segoe UI', sans-serif",
        transform: `translateY(${(1 - progress) * 24}px)`,
        opacity: progress,
      }}
    >
      <div
        style={{
          fontSize: 16,
          fontWeight: 900,
          letterSpacing: 2.4,
          color: PSICO_BRAND.accentAmber,
          textTransform: "uppercase",
        }}
      >
        {data.title}
      </div>
      <div style={{ display: "flex", gap: 16, marginTop: 14 }}>
        <div
          style={{
            flex: 1,
            padding: "14px 16px",
            borderRadius: 10,
            background: "rgba(239, 68, 68, 0.14)",
            border: "1.5px solid rgba(239, 68, 68, 0.65)",
            color: "#FEE2E2",
            fontSize: 20,
            fontWeight: 800,
            lineHeight: 1.28,
          }}
        >
          {data.optionA}
        </div>
        <div
          style={{
            flex: 1,
            padding: "14px 16px",
            borderRadius: 10,
            background: "rgba(56, 189, 248, 0.14)",
            border: "1.5px solid rgba(56, 189, 248, 0.65)",
            color: "#E0F2FE",
            fontSize: 20,
            fontWeight: 800,
            lineHeight: 1.28,
          }}
        >
          {data.optionB}
        </div>
      </div>
      <div
        style={{
          marginTop: 12,
          fontSize: 18,
          fontWeight: 700,
          color: "#CBD5E1",
        }}
      >
        {data.foot}
      </div>
    </div>
  );
};

const RuleCard: React.FC<{
  data: Extract<ShotOverlay, { type: "rule_card" }>;
  progress: number;
}> = ({ data, progress }) => {
  const color = ACCENT_MAP[data.color] || PSICO_BRAND.accentCyan;
  return (
    <div
      style={{
        position: "absolute",
        bottom: 66,
        left: 72,
        right: 72,
        padding: "22px 30px",
        borderRadius: 16,
        background: "rgba(7, 11, 20, 0.88)",
        border: `1.5px solid ${color}`,
        borderLeft: `8px solid ${color}`,
        backdropFilter: "blur(8px)",
        boxShadow: "0 18px 44px rgba(0, 0, 0, 0.72)",
        fontFamily: "'Montserrat', 'Segoe UI', sans-serif",
        transform: `translateY(${(1 - progress) * 22}px)`,
        opacity: progress,
      }}
    >
      <div
        style={{
          fontSize: 18,
          fontWeight: 900,
          letterSpacing: 2.6,
          color,
          textTransform: "uppercase",
        }}
      >
        {data.title}
      </div>
      <div style={{ display: "flex", gap: 28, marginTop: 14 }}>
        <div style={{ flex: 1 }}>
          <div style={{ fontSize: 14, fontWeight: 800, letterSpacing: 2, color: "#94A3B8" }}>
            {data.leftLabel}
          </div>
          <div style={{ marginTop: 4, fontSize: 23, fontWeight: 800, color: "#F8FAFC", lineHeight: 1.3 }}>
            {data.leftText}
          </div>
        </div>
        <div style={{ width: 2, background: "rgba(148,163,184,0.28)" }} />
        <div style={{ flex: 1 }}>
          <div style={{ fontSize: 14, fontWeight: 800, letterSpacing: 2, color }}>
            {data.rightLabel}
          </div>
          <div style={{ marginTop: 4, fontSize: 23, fontWeight: 800, color: "#E2E8F0", lineHeight: 1.3 }}>
            {data.rightText}
          </div>
        </div>
      </div>
    </div>
  );
};

const ChapterRibbon: React.FC<{
  chapter: L03Chapter;
  frame: number;
  fps: number;
}> = ({ chapter, frame, fps }) => {
  const enter = spring({ frame, fps, config: { damping: 16, stiffness: 120 } });
  const fadeOut = interpolate(frame, [95, 118], [1, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const op = enter * fadeOut;
  if (op <= 0.01) return null;
  const color = ACCENT_MAP[chapter.accent] || PSICO_BRAND.accentCyan;

  return (
    <div
      style={{
        position: "absolute",
        top: 124,
        left: 68,
        padding: "18px 30px",
        borderRadius: 14,
        background: "rgba(7, 11, 20, 0.88)",
        border: `1.5px solid ${color}`,
        borderLeft: `8px solid ${color}`,
        backdropFilter: "blur(8px)",
        boxShadow: "0 16px 40px rgba(0,0,0,0.7)",
        fontFamily: "'Montserrat', 'Segoe UI', sans-serif",
        transform: `translateX(${(1 - enter) * -36}px)`,
        opacity: op,
      }}
    >
      <div
        style={{
          fontSize: 18,
          fontWeight: 900,
          letterSpacing: 3.2,
          color,
          textTransform: "uppercase",
        }}
      >
        {chapter.code}
      </div>
      <div
        style={{
          marginTop: 4,
          fontSize: 34,
          fontWeight: 900,
          color: "#F8FAFC",
          letterSpacing: 0.6,
        }}
      >
        {chapter.title}
      </div>
    </div>
  );
};

const DocumentaryShot: React.FC<{
  shot: L03Shot;
  chapter: L03Chapter;
}> = ({ shot, chapter }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  const scale = interpolate(frame, [0, shot.remotionDurFrames], [1.0, 1.032], {
    extrapolateRight: "clamp",
  });

  const fadeIn = interpolate(frame, [0, 8], [0, 1], { extrapolateRight: "clamp" });
  const fadeOut = interpolate(
    frame,
    [Math.max(8, shot.remotionDurFrames - 8), shot.remotionDurFrames],
    [1, 0.85],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" },
  );

  const ovEnter = spring({
    frame: Math.max(0, frame - 8),
    fps,
    config: { damping: 16, stiffness: 120 },
  });
  const ovExit = interpolate(
    frame,
    [Math.max(20, shot.remotionDurFrames - 14), shot.remotionDurFrames],
    [1, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" },
  );
  const ovProgress = ovEnter * ovExit;
  const accentColor = ACCENT_MAP[chapter.accent] || PSICO_BRAND.accentCyan;

  return (
    <AbsoluteFill style={{ backgroundColor: PSICO_BRAND.bgDark, overflow: "hidden" }}>
      <OffthreadVideo
        src={staticFile(shot.videoStaticPath)}
        style={{
          width: "100%",
          height: "100%",
          objectFit: "cover",
          transform: `scale(${scale})`,
          opacity: fadeIn * fadeOut,
          filter: "contrast(1.06) saturate(1.08)",
        }}
      />

      {/* Viñeta cinematografica Noir sutil */}
      <AbsoluteFill
        style={{
          background:
            "radial-gradient(ellipse at center, rgba(0,0,0,0) 52%, rgba(5,9,18,0.62) 100%)",
          pointerEvents: "none",
        }}
      />

      {/* HUD Superior Minimalista 16:9 */}
      <div
        style={{
          position: "absolute",
          top: 38,
          left: 58,
          right: 58,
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
            padding: "8px 18px",
            borderRadius: 999,
            background: "rgba(9, 14, 26, 0.72)",
            border: `1.5px solid ${accentColor}`,
            backdropFilter: "blur(6px)",
          }}
        >
          <div
            style={{
              width: 9,
              height: 9,
              borderRadius: "50%",
              backgroundColor: accentColor,
              boxShadow: `0 0 12px ${accentColor}`,
            }}
          />
          <span
            style={{
              color: "#E2E8F0",
              fontSize: 17,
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
            letterSpacing: 2.2,
            opacity: 0.86,
            textShadow: "0 2px 12px rgba(0,0,0,0.85)",
          }}
        >
          <span style={{ color: "#F8FAFC" }}>PSICO</span>
          <span style={{ color: PSICO_BRAND.accentAmber }}>MISTERIO</span>
        </div>
      </div>

      {/* Cinta de capitulo solo al iniciar capitulo */}
      {shot.chapterIntro && <ChapterRibbon chapter={chapter} frame={frame} fps={fps} />}

      {/* Motion graphics documentales puntuales (CERO subtitulos fijos abajo!) */}
      {shot.overlay && shot.overlay.type === "stat" && (
        <StatCallout data={shot.overlay} progress={ovProgress} />
      )}
      {shot.overlay && shot.overlay.type === "quote" && (
        <QuoteBanner data={shot.overlay} progress={ovProgress} />
      )}
      {shot.overlay && shot.overlay.type === "mini_test" && (
        <MiniTestCard data={shot.overlay} progress={ovProgress} />
      )}
      {shot.overlay && shot.overlay.type === "rule_card" && (
        <RuleCard data={shot.overlay} progress={ovProgress} />
      )}
    </AbsoluteFill>
  );
};

export const LargoL03Bugs: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const shots = manifest.shots as L03Shot[];
  const chapters = manifest.chapters as L03Chapter[];
  const chapterMap = new Map<number, L03Chapter>(chapters.map((c) => [c.id, c]));
  const progressPct = Math.min(100, (frame / durationInFrames) * 100);

  return (
    <AbsoluteFill style={{ backgroundColor: PSICO_BRAND.bgDark }}>
      {shots.map((shot) => {
        const ch = chapterMap.get(shot.chapter) ?? chapters[0];
        return (
          <Sequence
            key={shot.id}
            from={shot.remotionStartFrame}
            durationInFrames={shot.remotionDurFrames}
            name={shot.id}
          >
            <DocumentaryShot shot={shot} chapter={ch} />
          </Sequence>
        );
      })}

      {/* Barra de progreso cine ultra-fina arriba */}
      <div
        style={{
          position: "absolute",
          top: 0,
          left: 0,
          right: 0,
          height: 5,
          backgroundColor: "rgba(255,255,255,0.10)",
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

      {/* Audio Maestro + BGM Documental 0% copyright (11.5%) + SFX puntuales */}
      <Audio src={staticFile(manifest.narrationStaticPath)} volume={1.0} />
      <Audio src={staticFile(manifest.bgmStaticPath)} volume={0.115} />

      {shots.flatMap((shot) =>
        shot.sfx.map((s, idx) => (
          <Sequence
            key={`${shot.id}-sfx-${idx}`}
            from={Math.max(0, shot.remotionStartFrame + Math.round(s.offsetSec * 30))}
            durationInFrames={75}
          >
            <Audio src={staticFile(s.file)} volume={s.volume * 0.42} />
          </Sequence>
        )),
      )}
    </AbsoluteFill>
  );
};
