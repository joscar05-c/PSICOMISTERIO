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
import manifest from "./l02_manifest.json";

export type AccentKey = "amber" | "cyan" | "red" | "emerald";

export type ShotOverlay =
  | {
      type: "asch_card";
      standard: number;
      lines: number[];
      highlight: string | null;
      label: string;
    }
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
    };

export interface L02Shot {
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

export interface L02Chapter {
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

const AschCardOverlay: React.FC<{
  data: Extract<ShotOverlay, { type: "asch_card" }>;
  progress: number;
}> = ({ data, progress }) => {
  const letters = ["A", "B", "C"];
  const maxH = 148;
  return (
    <div
      style={{
        position: "absolute",
        bottom: 64,
        right: 64,
        padding: "20px 26px",
        borderRadius: 16,
        background: "rgba(8, 13, 24, 0.84)",
        border: `1.5px solid rgba(56, 189, 248, 0.55)`,
        backdropFilter: "blur(8px)",
        boxShadow: "0 18px 44px rgba(0, 0, 0, 0.65)",
        fontFamily: "'Montserrat', 'Segoe UI', sans-serif",
        transform: `translateY(${(1 - progress) * 24}px)`,
        opacity: progress,
      }}
    >
      <div
        style={{
          fontSize: 15,
          fontWeight: 800,
          letterSpacing: 2.2,
          color: PSICO_BRAND.accentCyan,
          marginBottom: 14,
          textTransform: "uppercase",
        }}
      >
        {data.label}
      </div>
      <div style={{ display: "flex", alignItems: "flex-end", gap: 24 }}>
        {/* Tarjeta Izquierda: X */}
        <div
          style={{
            width: 96,
            height: 190,
            borderRadius: 10,
            background: "#F1F5F9",
            display: "flex",
            flexDirection: "column",
            alignItems: "center",
            justifyContent: "flex-end",
            paddingBottom: 14,
            boxShadow: "inset 0 0 0 2px #CBD5E1",
          }}
        >
          <div
            style={{
              width: 10,
              height: Math.round(data.standard * maxH),
              backgroundColor: "#0F172A",
              borderRadius: 2,
            }}
          />
          <div style={{ marginTop: 10, fontSize: 18, fontWeight: 900, color: "#0F172A" }}>X</div>
        </div>

        {/* Tarjeta Derecha: A, B, C */}
        <div
          style={{
            width: 224,
            height: 190,
            borderRadius: 10,
            background: "#F1F5F9",
            display: "flex",
            alignItems: "flex-end",
            justifyContent: "space-around",
            padding: "0 16px 14px 16px",
            boxShadow: "inset 0 0 0 2px #CBD5E1",
          }}
        >
          {data.lines.map((ratio, idx) => {
            const letter = letters[idx];
            const isCorrect = data.highlight === letter;
            const isWrong = data.highlight === `${letter}_WRONG`;
            const barColor = isWrong
              ? PSICO_BRAND.accentRed
              : isCorrect
                ? "#0284C7"
                : "#0F172A";
            return (
              <div
                key={letter}
                style={{
                  display: "flex",
                  flexDirection: "column",
                  alignItems: "center",
                }}
              >
                <div
                  style={{
                    width: isCorrect || isWrong ? 12 : 10,
                    height: Math.round(ratio * maxH),
                    backgroundColor: barColor,
                    borderRadius: 2,
                    boxShadow: isWrong
                      ? "0 0 16px rgba(239,68,68,0.8)"
                      : isCorrect
                        ? "0 0 14px rgba(56,189,248,0.8)"
                        : "none",
                  }}
                />
                <div
                  style={{
                    marginTop: 10,
                    fontSize: 18,
                    fontWeight: 900,
                    color: barColor,
                  }}
                >
                  {letter}
                </div>
              </div>
            );
          })}
        </div>
      </div>
    </div>
  );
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
        maxWidth: 680,
        padding: "20px 30px",
        borderRadius: 14,
        background: "rgba(8, 13, 24, 0.82)",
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
        background: "rgba(7, 11, 20, 0.84)",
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

const ChapterRibbon: React.FC<{
  chapter: L02Chapter;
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
        top: 132,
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
          fontSize: 36,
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

const ShotClip16x9: React.FC<{
  shot: L02Shot;
  chapterInfo: L02Chapter;
}> = ({ shot, chapterInfo }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();

  // Micro-zoom sutil y continuo en 16:9
  const scale = interpolate(frame, [0, shot.remotionDurFrames], [1.0, 1.032], {
    extrapolateRight: "clamp",
  });

  // Transicion cinematografica suave al inicio de capitulo
  const chapterFade = shot.chapterIntro
    ? interpolate(frame, [0, 14], [0, 1], { extrapolateRight: "clamp" })
    : 1;

  const ovEnter = spring({
    frame: Math.max(0, frame - 8),
    fps,
    config: { damping: 16, stiffness: 130 },
  });
  const ovExit = interpolate(
    frame,
    [Math.max(12, shot.remotionDurFrames - 14), shot.remotionDurFrames],
    [1, 0],
    { extrapolateLeft: "clamp", extrapolateRight: "clamp" },
  );
  const ovProgress = Math.max(0, Math.min(1, ovEnter * ovExit));

  const accentColor = ACCENT_MAP[chapterInfo.accent] || PSICO_BRAND.accentCyan;

  return (
    <AbsoluteFill style={{ backgroundColor: PSICO_BRAND.bgDark, overflow: "hidden", opacity: chapterFade }}>
      <OffthreadVideo
        src={staticFile(shot.videoStaticPath)}
        style={{
          width: "100%",
          height: "100%",
          objectFit: "cover",
          transform: `scale(${scale})`,
          filter: "contrast(1.05) saturate(1.08)",
        }}
      />

      {/* Viñeta Noir cinematografica sutil 16:9 */}
      <AbsoluteFill
        style={{
          background:
            "radial-gradient(ellipse at center, rgba(0,0,0,0) 56%, rgba(4,8,18,0.62) 100%)",
          pointerEvents: "none",
        }}
      />

      {/* HUD Superior Minimalista de Expediente */}
      <div
        style={{
          position: "absolute",
          top: 40,
          left: 56,
          right: 56,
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
            border: `1.5px solid ${accentColor}AA`,
            backdropFilter: "blur(6px)",
          }}
        >
          <div
            style={{
              width: 9,
              height: 9,
              borderRadius: "50%",
              backgroundColor: accentColor,
              boxShadow: `0 0 10px ${accentColor}`,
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
            letterSpacing: 2.4,
            opacity: 0.85,
            textShadow: "0 2px 10px rgba(0,0,0,0.85)",
          }}
        >
          <span style={{ color: "#F8FAFC" }}>PSICO</span>
          <span style={{ color: PSICO_BRAND.accentAmber }}>MISTERIO</span>
        </div>
      </div>

      {/* Cinta de Capitulo */}
      {shot.chapterIntro && <ChapterRibbon chapter={chapterInfo} frame={frame} fps={fps} />}

      {/* Motion Graphics Clinicos Limpios (sin tapar la accion 3D) */}
      {shot.overlay && ovProgress > 0.01 && shot.overlay.type === "asch_card" && (
        <AschCardOverlay data={shot.overlay} progress={ovProgress} />
      )}
      {shot.overlay && ovProgress > 0.01 && shot.overlay.type === "stat" && (
        <StatCallout data={shot.overlay} progress={ovProgress} />
      )}
      {shot.overlay && ovProgress > 0.01 && shot.overlay.type === "quote" && (
        <QuoteBanner data={shot.overlay} progress={ovProgress} />
      )}
    </AbsoluteFill>
  );
};

export const LargoL02Asch: React.FC = () => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const shots = manifest.shots as L02Shot[];
  const chapters = manifest.chapters as L02Chapter[];
  const chapterById = new Map<number, L02Chapter>(chapters.map((c) => [c.id, c]));
  const progressPct = Math.min(100, (frame / durationInFrames) * 100);

  return (
    <AbsoluteFill style={{ backgroundColor: PSICO_BRAND.bgDark }}>
      {shots.map((shot) => {
        const ch = chapterById.get(shot.chapter) || chapters[0];
        return (
          <Sequence
            key={shot.id}
            from={shot.remotionStartFrame}
            durationInFrames={shot.remotionDurFrames}
            name={shot.id}
          >
            <ShotClip16x9 shot={shot} chapterInfo={ch} />
          </Sequence>
        );
      })}

      {/* Barra fina de progreso documental abajo */}
      <div
        style={{
          position: "absolute",
          bottom: 0,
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

      {/* Narracion Maestra AlvaroNeural */}
      <Audio src={staticFile(manifest.narrationStaticPath)} volume={1.0} />

      {/* BGM Documental Noir 0% Copyright (11% vol) */}
      <Audio src={staticFile(manifest.bgmStaticPath)} volume={0.11} />

      {/* SFX Puntuales Sincronizados */}
      {shots.flatMap((shot) =>
        shot.sfx.map((s, idx) => {
          const sfxFrame = Math.max(0, shot.remotionStartFrame + Math.round(s.offsetSec * 30));
          return (
            <Sequence key={`${shot.id}-sfx-${idx}`} from={sfxFrame} durationInFrames={90}>
              <Audio src={staticFile(s.file)} volume={s.volume * 0.45} />
            </Sequence>
          );
        }),
      )}
    </AbsoluteFill>
  );
};
