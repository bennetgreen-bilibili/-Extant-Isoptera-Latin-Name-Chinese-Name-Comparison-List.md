import React from "react";
import {
  AbsoluteFill,
  Audio,
  Img,
  Sequence,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";

export interface VerifiedFact {
  fact_id: string;
  category: string;
  statement_short: string;
  source_ids: string[];
}

export interface TaxonMetrics {
  soldier_head_length_mm?: string;
  scale_bar_mm?: number;
  source_ids?: string[];
}

export interface VisualAsset {
  mode: "species_photo" | "genus_fallback" | "info_card" | string;
  file_path: string;
  license_label?: string;
  credit_text?: string;
}

export interface TermiteVideoProps {
  video_id: string;
  language: string;
  audio_path?: string;
  subtitle_path?: string;
  taxon: {
    scientific_name: string;
    author_year: string;
    common_name: string;
    family: string;
    genus: string;
  };
  verified_facts: VerifiedFact[];
  metrics?: TaxonMetrics | null;
  visual_asset?: VisualAsset | null;
  /** Optional runtime metadata injected by Root calculateMetadata / batch_render.js */
  audio_available?: boolean;
  subtitle_content?: string;
}

interface SrtCue {
  startSec: number;
  endSec: number;
  text: string;
}

const COLORS = {
  bg: "#141619",
  cardBg: "#1E2227",
  border: "#343A42",
  accent: "#D9B372",
  textPrimary: "#F4F1EA",
  textSecondary: "#B8BDC6",
  textMuted: "#878E99",
};

const SAFE = {
  top: 150,
  bottom: 320,
  right: 120,
  left: 72,
};

function resolveAssetSrc(filePath: string): string {
  if (/^(https?:|data:|file:)/i.test(filePath)) {
    return filePath;
  }
  return staticFile(filePath.replace(/^[\\/]+/, ""));
}

function formatRefBadge(sourceIds?: string[]): string | null {
  if (!sourceIds || sourceIds.length === 0) return null;
  const unique = Array.from(new Set(sourceIds.filter(Boolean)));
  if (unique.length === 0) return null;
  return `Ref: ${unique.join(", ")}`;
}

function parseSrt(raw?: string): SrtCue[] {
  if (!raw || !raw.trim()) return [];
  const blocks = raw.replace(/\r\n/g, "\n").trim().split(/\n\n+/);
  const cues: SrtCue[] = [];

  const toSec = (t: string): number => {
    const match = t.trim().match(/^(\d{2}):(\d{2}):(\d{2})[,.](\d{3})$/);
    if (!match) return 0;
    const [, h, m, s, ms] = match;
    return Number(h) * 3600 + Number(m) * 60 + Number(s) + Number(ms) / 1000;
  };

  for (const block of blocks) {
    const lines = block.split("\n").map((l) => l.trim()).filter(Boolean);
    const timeLineIdx = lines.findIndex((l) => l.includes("-->"));
    if (timeLineIdx === -1) continue;
    const [startRaw, endRaw] = lines[timeLineIdx].split("-->");
    const text = lines.slice(timeLineIdx + 1).join("\n").trim();
    if (!text) continue;
    cues.push({
      startSec: toSec(startRaw),
      endSec: toSec(endRaw),
      text,
    });
  }
  return cues;
}

const ScientificName: React.FC<{
  scientificName: string;
  genus: string;
  authorYear?: string;
  fontSize?: number;
  color?: string;
}> = ({
  scientificName,
  genus,
  authorYear,
  fontSize = 46,
  color = COLORS.textPrimary,
}) => {
  const trimmedFull = scientificName.trim();
  const trimmedGenus = genus.trim();
  const startsWithGenus =
    trimmedGenus.length > 0 && trimmedFull.startsWith(trimmedGenus);
  const rest = startsWithGenus
    ? trimmedFull.slice(trimmedGenus.length)
    : trimmedFull;

  return (
    <span style={{ fontSize, lineHeight: 1.25, color }}>
      <span style={{ fontStyle: "italic", fontWeight: 600 }}>
        {startsWithGenus ? (
          <>
            <span style={{ whiteSpace: "nowrap" }}>{trimmedGenus}</span>
            {rest}
          </>
        ) : (
          trimmedFull
        )}
      </span>
      {authorYear ? (
        <span
          style={{
            fontStyle: "normal",
            fontWeight: 400,
            fontSize: Math.round(fontSize * 0.62),
            color: COLORS.textSecondary,
            marginLeft: 14,
            whiteSpace: "nowrap",
          }}
        >
          {authorYear}
        </span>
      ) : null}
    </span>
  );
};

const RefBadge: React.FC<{ sourceIds?: string[] }> = ({ sourceIds }) => {
  const label = formatRefBadge(sourceIds);
  if (!label) return null;
  return (
    <div
      style={{
        position: "absolute",
        top: 24,
        right: 26,
        padding: "6px 12px",
        borderRadius: 6,
        border: `1px solid ${COLORS.border}`,
        backgroundColor: "#141619CC",
        color: COLORS.textSecondary,
        fontSize: 22,
        letterSpacing: 0.4,
        fontFamily: "ui-monospace, SFMono-Regular, Menlo, monospace",
      }}
    >
      {label}
    </div>
  );
};

const ScaleBar: React.FC<{ metrics: TaxonMetrics }> = ({ metrics }) => {
  if (
    !metrics.soldier_head_length_mm &&
    typeof metrics.scale_bar_mm !== "number"
  ) {
    return null;
  }
  const barWidth =
    typeof metrics.scale_bar_mm === "number" && metrics.scale_bar_mm > 0
      ? Math.max(120, Math.min(460, Math.round(metrics.scale_bar_mm * 140)))
      : 220;

  return (
    <div
      style={{
        marginTop: 40,
        padding: "26px 28px",
        borderRadius: 12,
        backgroundColor: "#171A1E",
        border: `1px solid ${COLORS.border}`,
        position: "relative",
      }}
    >
      <RefBadge sourceIds={metrics.source_ids} />
      <div
        style={{
          fontSize: 24,
          color: COLORS.textMuted,
          letterSpacing: 1,
          marginBottom: 14,
        }}
      >
        {metrics.soldier_head_length_mm || ""}
      </div>
      <div style={{ display: "flex", alignItems: "center", gap: 18 }}>
        <div
          style={{
            width: barWidth,
            height: 4,
            backgroundColor: COLORS.accent,
            position: "relative",
          }}
        >
          <div
            style={{
              position: "absolute",
              left: 0,
              top: -8,
              width: 3,
              height: 20,
              backgroundColor: COLORS.accent,
            }}
          />
          <div
            style={{
              position: "absolute",
              right: 0,
              top: -8,
              width: 3,
              height: 20,
              backgroundColor: COLORS.accent,
            }}
          />
        </div>
        {typeof metrics.scale_bar_mm === "number" ? (
          <div
            style={{
              fontSize: 24,
              color: COLORS.accent,
              fontFamily: "ui-monospace, SFMono-Regular, Menlo, monospace",
            }}
          >
            {metrics.scale_bar_mm} mm
          </div>
        ) : null}
      </div>
    </div>
  );
};

const VisualPanel: React.FC<{
  asset?: VisualAsset | null;
  genus: string;
}> = ({ asset, genus }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();

  const filePath = asset?.file_path?.trim() ?? "";
  const mode = asset?.mode ?? "info_card";
  const showImage =
    filePath.length > 0 &&
    (mode === "species_photo" || mode === "genus_fallback");

  if (!showImage) {
    return null;
  }

  const scale = interpolate(frame, [0, durationInFrames], [1.0, 1.07], {
    extrapolateRight: "clamp",
  });
  const creditParts = [asset?.credit_text, asset?.license_label]
    .map((s) => s?.trim())
    .filter(Boolean);

  return (
    <div
      style={{
        position: "relative",
        width: "100%",
        height: 420,
        borderRadius: 16,
        overflow: "hidden",
        border: `1px solid ${COLORS.border}`,
        marginBottom: 42,
        backgroundColor: "#0E1012",
      }}
    >
      <Img
        src={resolveAssetSrc(filePath)}
        style={{
          width: "100%",
          height: "100%",
          objectFit: "cover",
          transform: `scale(${scale})`,
        }}
      />
      {mode === "genus_fallback" ? (
        <div
          style={{
            position: "absolute",
            top: 20,
            left: 20,
            padding: "8px 16px",
            borderRadius: 8,
            backgroundColor: "#141619DD",
            border: `1px solid ${COLORS.accent}`,
            color: COLORS.accent,
            fontSize: 24,
            fontWeight: 500,
          }}
        >
          同属示意 ·{" "}
          <span style={{ fontStyle: "italic", whiteSpace: "nowrap" }}>
            {genus}
          </span>{" "}
          sp.
        </div>
      ) : null}
      {creditParts.length > 0 ? (
        <div
          style={{
            position: "absolute",
            bottom: 0,
            left: 0,
            right: 0,
            padding: "12px 18px",
            background: "linear-gradient(transparent, rgba(10,12,14,0.88))",
            color: COLORS.textSecondary,
            fontSize: 21,
          }}
        >
          {creditParts.join(" · ")}
        </div>
      ) : null}
    </div>
  );
};

const SegmentCard: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const enter = spring({
    frame,
    fps,
    config: { damping: 20, stiffness: 120, mass: 0.7 },
  });
  const translateY = interpolate(enter, [0, 1], [28, 0]);
  const opacity = interpolate(frame, [0, 12], [0, 1], {
    extrapolateRight: "clamp",
  });

  return (
    <div
      style={{
        opacity,
        transform: `translateY(${translateY}px)`,
        width: "100%",
      }}
    >
      {children}
    </div>
  );
};

const SubtitleOverlay: React.FC<{ content?: string }> = ({ content }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const cues = React.useMemo(() => parseSrt(content), [content]);
  if (cues.length === 0) return null;

  const nowSec = frame / fps;
  const active = cues.find((c) => nowSec >= c.startSec && nowSec <= c.endSec);
  if (!active) return null;

  return (
    <div
      style={{
        position: "absolute",
        left: SAFE.left,
        right: SAFE.right,
        bottom: SAFE.bottom,
        display: "flex",
        justifyContent: "center",
        pointerEvents: "none",
      }}
    >
      <div
        style={{
          padding: "14px 24px",
          borderRadius: 10,
          backgroundColor: "rgba(12, 14, 17, 0.86)",
          border: `1px solid ${COLORS.border}`,
          color: COLORS.textPrimary,
          fontSize: 34,
          lineHeight: 1.4,
          textAlign: "center",
          whiteSpace: "pre-wrap",
          maxWidth: "100%",
        }}
      >
        {active.text}
      </div>
    </div>
  );
};

export const TermiteCard: React.FC<TermiteVideoProps> = (props) => {
  const { durationInFrames } = useVideoConfig();
  const {
    video_id,
    audio_path,
    audio_available,
    subtitle_content,
    taxon,
    verified_facts,
    metrics,
    visual_asset,
  } = props;

  // 5-segment proportional timeline
  const s1 = Math.max(1, Math.round(durationInFrames * 0.14));
  const s2 = Math.max(1, Math.round(durationInFrames * 0.2));
  const s3 = Math.max(1, Math.round(durationInFrames * 0.26));
  const s4 = Math.max(1, Math.round(durationInFrames * 0.22));
  const s5 = Math.max(1, durationInFrames - s1 - s2 - s3 - s4);

  const fact1 = verified_facts[0] ?? null;
  const fact2 = verified_facts[1] ?? null;

  const allSources = Array.from(
    new Set([
      ...verified_facts.flatMap((f) => f.source_ids ?? []),
      ...(metrics?.source_ids ?? []),
    ])
  ).filter(Boolean);

  return (
    <AbsoluteFill
      style={{
        backgroundColor: COLORS.bg,
        color: COLORS.textPrimary,
        fontFamily:
          '"Noto Sans SC", "PingFang SC", "Microsoft YaHei", system-ui, sans-serif',
      }}
    >
      {audio_available && audio_path ? (
        <Audio src={resolveAssetSrc(audio_path)} />
      ) : null}

      {/* Top safe-area subtle ID line */}
      <div
        style={{
          position: "absolute",
          top: SAFE.top,
          left: SAFE.left,
          right: SAFE.right,
          bottom: SAFE.bottom,
          display: "flex",
          flexDirection: "column",
          justifyContent: "flex-start",
        }}
      >
        {/* Header bar */}
        <div
          style={{
            display: "flex",
            justifyContent: "space-between",
            alignItems: "center",
            paddingBottom: 22,
            marginBottom: 42,
            borderBottom: `1px solid ${COLORS.border}`,
          }}
        >
          <span
            style={{
              fontSize: 24,
              color: COLORS.textMuted,
              fontFamily: "ui-monospace, SFMono-Regular, Menlo, monospace",
              letterSpacing: 1,
            }}
          >
            {video_id}
          </span>
          <span
            style={{
              fontSize: 24,
              color: COLORS.accent,
              fontStyle: "italic",
              whiteSpace: "nowrap",
            }}
          >
            {taxon.family}
          </span>
        </div>

        {/* Visual asset (auto-hidden for info_card or empty file_path) */}
        <VisualPanel asset={visual_asset} genus={taxon.genus} />

        {/* Segment 1: Opening Title */}
        <Sequence from={0} durationInFrames={s1}>
          <SegmentCard>
            <div
              style={{
                padding: "56px 44px",
                borderRadius: 18,
                backgroundColor: COLORS.cardBg,
                border: `1px solid ${COLORS.border}`,
              }}
            >
              <div
                style={{
                  fontSize: 74,
                  fontWeight: 700,
                  color: COLORS.textPrimary,
                  letterSpacing: 2,
                  marginBottom: 28,
                  lineHeight: 1.15,
                }}
              >
                {taxon.common_name}
              </div>
              <ScientificName
                scientificName={taxon.scientific_name}
                genus={taxon.genus}
                authorYear={taxon.author_year}
                fontSize={44}
                color={COLORS.accent}
              />
            </div>
          </SegmentCard>
        </Sequence>

        {/* Segment 2: Taxonomy Placement (Family -> Genus -> Species) */}
        <Sequence from={s1} durationInFrames={s2}>
          <SegmentCard>
            <div
              style={{
                padding: "48px 44px",
                borderRadius: 18,
                backgroundColor: COLORS.cardBg,
                border: `1px solid ${COLORS.border}`,
              }}
            >
              <div
                style={{
                  display: "flex",
                  flexDirection: "column",
                  gap: 28,
                }}
              >
                <div
                  style={{
                    fontSize: 36,
                    color: COLORS.textSecondary,
                    paddingLeft: 18,
                    borderLeft: `4px solid ${COLORS.border}`,
                  }}
                >
                  {taxon.family}
                </div>
                <div
                  style={{
                    fontSize: 42,
                    color: COLORS.textPrimary,
                    fontStyle: "italic",
                    whiteSpace: "nowrap",
                    paddingLeft: 18,
                    marginLeft: 28,
                    borderLeft: `4px solid ${COLORS.border}`,
                  }}
                >
                  {taxon.genus}
                </div>
                <div
                  style={{
                    padding: "24px 26px",
                    marginLeft: 56,
                    borderRadius: 12,
                    backgroundColor: "#141619",
                    borderLeft: `6px solid ${COLORS.accent}`,
                  }}
                >
                  <ScientificName
                    scientificName={taxon.scientific_name}
                    genus={taxon.genus}
                    authorYear={taxon.author_year}
                    fontSize={44}
                    color={COLORS.accent}
                  />
                  <div
                    style={{
                      marginTop: 14,
                      fontSize: 32,
                      color: COLORS.textPrimary,
                    }}
                  >
                    {taxon.common_name}
                  </div>
                </div>
              </div>
            </div>
          </SegmentCard>
        </Sequence>

        {/* Segment 3: Core Fact 1 + optional ScaleBar */}
        <Sequence from={s1 + s2} durationInFrames={s3}>
          <SegmentCard>
            <div
              style={{
                position: "relative",
                padding: "64px 42px 48px",
                borderRadius: 18,
                backgroundColor: COLORS.cardBg,
                border: `1px solid ${COLORS.border}`,
              }}
            >
              {fact1 ? (
                <>
                  <RefBadge sourceIds={fact1.source_ids} />
                  <div
                    style={{
                      fontSize: 24,
                      color: COLORS.accent,
                      textTransform: "uppercase",
                      letterSpacing: 1.5,
                      marginBottom: 22,
                    }}
                  >
                    {fact1.fact_id} · {fact1.category}
                  </div>
                  <div
                    style={{
                      fontSize: 48,
                      fontWeight: 600,
                      lineHeight: 1.45,
                      color: COLORS.textPrimary,
                    }}
                  >
                    {fact1.statement_short}
                  </div>
                </>
              ) : null}
              {metrics ? <ScaleBar metrics={metrics} /> : null}
            </div>
          </SegmentCard>
        </Sequence>

        {/* Segment 4: Core Fact 2 */}
        <Sequence from={s1 + s2 + s3} durationInFrames={s4}>
          <SegmentCard>
            <div
              style={{
                position: "relative",
                padding: "64px 42px 54px",
                borderRadius: 18,
                backgroundColor: COLORS.cardBg,
                border: `1px solid ${COLORS.border}`,
              }}
            >
              {fact2 ? (
                <>
                  <RefBadge sourceIds={fact2.source_ids} />
                  <div
                    style={{
                      fontSize: 24,
                      color: COLORS.accent,
                      textTransform: "uppercase",
                      letterSpacing: 1.5,
                      marginBottom: 22,
                    }}
                  >
                    {fact2.fact_id} · {fact2.category}
                  </div>
                  <div
                    style={{
                      fontSize: 48,
                      fontWeight: 600,
                      lineHeight: 1.45,
                      color: COLORS.textPrimary,
                    }}
                  >
                    {fact2.statement_short}
                  </div>
                </>
              ) : null}
            </div>
          </SegmentCard>
        </Sequence>

        {/* Segment 5: Sources Summary Closing */}
        <Sequence from={s1 + s2 + s3 + s4} durationInFrames={s5}>
          <SegmentCard>
            <div
              style={{
                padding: "48px 42px",
                borderRadius: 18,
                backgroundColor: COLORS.cardBg,
                border: `1px solid ${COLORS.border}`,
              }}
            >
              <div
                style={{
                  fontSize: 38,
                  fontWeight: 600,
                  color: COLORS.textPrimary,
                  marginBottom: 14,
                }}
              >
                {taxon.common_name}
              </div>
              <div style={{ marginBottom: 38 }}>
                <ScientificName
                  scientificName={taxon.scientific_name}
                  genus={taxon.genus}
                  authorYear={taxon.author_year}
                  fontSize={36}
                  color={COLORS.accent}
                />
              </div>
              <div
                style={{
                  borderTop: `1px solid ${COLORS.border}`,
                  paddingTop: 28,
                  display: "flex",
                  flexWrap: "wrap",
                  gap: 16,
                }}
              >
                {allSources.map((sid) => (
                  <span
                    key={sid}
                    style={{
                      padding: "10px 18px",
                      borderRadius: 8,
                      backgroundColor: "#141619",
                      border: `1px solid ${COLORS.border}`,
                      color: COLORS.textSecondary,
                      fontSize: 28,
                      fontFamily:
                        "ui-monospace, SFMono-Regular, Menlo, monospace",
                    }}
                  >
                    Ref: {sid}
                  </span>
                ))}
              </div>
            </div>
          </SegmentCard>
        </Sequence>
      </div>

      {/* Synced SRT subtitles inside bottom safe zone */}
      <SubtitleOverlay content={subtitle_content} />
    </AbsoluteFill>
  );
};
