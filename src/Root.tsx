import React from "react";
import { Composition, CalculateMetadataFunction, staticFile } from "remotion";
import { getAudioDurationInSeconds } from "@remotion/media-utils";
import { TermiteCard, TermiteVideoProps } from "./TermiteCard";
import sampleData from "../sample_001.json";

const FPS = 30;
const DEFAULT_DURATION_SEC = 30;

const calculateMetadata: CalculateMetadataFunction<TermiteVideoProps> = async ({
  props,
}) => {
  let durationSec = DEFAULT_DURATION_SEC;
  let audioAvailable = props.audio_available ?? false;
  let subtitleContent = props.subtitle_content ?? "";

  if (props.audio_path && props.audio_available !== false) {
    try {
      const src = /^(https?:|data:|file:)/i.test(props.audio_path)
        ? props.audio_path
        : staticFile(props.audio_path.replace(/^[\\/]+/, ""));
      const res = await fetch(src, { method: "HEAD" });
      if (res.ok) {
        const probed = await getAudioDurationInSeconds(src);
        if (Number.isFinite(probed) && probed > 0) {
          durationSec = probed;
          audioAvailable = true;
        }
      }
    } catch {
      audioAvailable = false;
    }
  }

  if (props.subtitle_path && !subtitleContent) {
    try {
      const src = /^(https?:|data:|file:)/i.test(props.subtitle_path)
        ? props.subtitle_path
        : staticFile(props.subtitle_path.replace(/^[\\/]+/, ""));
      const res = await fetch(src);
      if (res.ok) {
        subtitleContent = await res.text();
      }
    } catch {
      subtitleContent = "";
    }
  }

  return {
    durationInFrames: Math.max(1, Math.ceil(durationSec * FPS)),
    props: {
      ...props,
      audio_available: audioAvailable,
      subtitle_content: subtitleContent,
    },
  };
};

export const RemotionRoot: React.FC = () => {
  return (
    <Composition
      id="TermiteCard"
      component={TermiteCard}
      durationInFrames={DEFAULT_DURATION_SEC * FPS}
      fps={FPS}
      width={1080}
      height={1920}
      defaultProps={sampleData as TermiteVideoProps}
      calculateMetadata={calculateMetadata}
    />
  );
};
