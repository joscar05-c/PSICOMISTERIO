import React from "react";
import { useCurrentFrame, useVideoConfig } from "remotion";

export interface TimedWord {
  text: string;
  start: number;
  dur: number;
  highlight?: "amber" | "cyan" | "red";
}

interface Props {
  words: TimedWord[];
  topPercent?: number;
  maxWordsPerLine?: number;
}

/**
 * Subtitulos exactos palabra por palabra (WordBoundary de edge-tts)
 * calibrados para zona segura de YouTube Shorts y Facebook Reels (67% desde arriba).
 */
export const WordByWordCaptions: React.FC<Props> = ({
  words,
  topPercent = 67,
  maxWordsPerLine = 3,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const now = frame / fps;

  // Agrupar palabras en bloques cortos de 2-3 palabras
  const groups: TimedWord[][] = [];
  for (let i = 0; i < words.length; i += maxWordsPerLine) {
    groups.push(words.slice(i, i + maxWordsPerLine));
  }

  const activeGroup = groups.find((g) => {
    const start = g[0].start;
    const last = g[g.length - 1];
    const end = last.start + last.dur + 0.14;
    return now >= start && now <= end;
  });

  if (!activeGroup) return null;

  const colorMap: Record<string, string> = {
    amber: "#F59E0B",
    cyan: "#38BDF8",
    red: "#EF4444",
  };

  return (
    <div
      style={{
        position: "absolute",
        top: `${topPercent}%`,
        left: 48,
        right: 48,
        display: "flex",
        justifyContent: "center",
        flexWrap: "wrap",
        columnGap: 22,
        rowGap: 10,
        pointerEvents: "none",
        fontFamily: "'Montserrat', 'Segoe UI', 'Arial Black', sans-serif",
      }}
    >
      {activeGroup.map((w, idx) => {
        const isActive = now >= w.start && now <= w.start + w.dur + 0.08;
        const baseColor = w.highlight ? colorMap[w.highlight] : "#F8FAFC";
        return (
          <span
            key={`${w.start}-${idx}`}
            style={{
              fontSize: 60,
              fontWeight: 900,
              textTransform: "uppercase",
              letterSpacing: 1.5,
              color: isActive ? (w.highlight ? baseColor : "#F59E0B") : baseColor,
              transform: isActive ? "scale(1.06)" : "scale(1.0)",
              textShadow:
                "0 6px 0 #05070D, 0 0 24px rgba(0,0,0,0.92), -3px -3px 0 #05070D, 3px -3px 0 #05070D, -3px 3px 0 #05070D, 3px 3px 0 #05070D",
            }}
          >
            {w.text}
          </span>
        );
      })}
    </div>
  );
};
