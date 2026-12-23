const fs = require("fs");
const path = require("path");
const { execFileSync } = require("child_process");

const inputDir = path.resolve(process.argv[2] || ".");
const onlyVideoId = process.argv[3] || null;
const outDir = path.resolve("out");
const tmpDir = path.resolve("_tmp");

fs.mkdirSync(outDir, { recursive: true });
fs.mkdirSync(tmpDir, { recursive: true });

function isVideoSpec(data) {
  return (
    data &&
    typeof data === "object" &&
    typeof data.video_id === "string" &&
    data.taxon &&
    typeof data.taxon.scientific_name === "string" &&
    Array.isArray(data.verified_facts)
  );
}

const jsonFiles = fs
  .readdirSync(inputDir)
  .filter((f) => f.endsWith(".json"))
  .map((f) => path.join(inputDir, f));

for (const filePath of jsonFiles) {
  let raw;
  try {
    raw = JSON.parse(fs.readFileSync(filePath, "utf8"));
  } catch {
    continue;
  }

  if (!isVideoSpec(raw)) continue;
  if (onlyVideoId && raw.video_id !== onlyVideoId) continue;

  const props = { ...raw };

  // Check audio existence
  if (props.audio_path) {
    const absAudio = path.resolve(inputDir, props.audio_path);
    const pubAudio = path.resolve("public", props.audio_path);
    props.audio_available = fs.existsSync(absAudio) || fs.existsSync(pubAudio);
  } else {
    props.audio_available = false;
  }

  // Load SRT subtitle content if present locally
  if (props.subtitle_path) {
    const absSub = path.resolve(inputDir, props.subtitle_path);
    const pubSub = path.resolve("public", props.subtitle_path);
    const targetSub = fs.existsSync(absSub)
      ? absSub
      : fs.existsSync(pubSub)
      ? pubSub
      : null;
    if (targetSub) {
      props.subtitle_content = fs.readFileSync(targetSub, "utf8");
    }
  }

  const propsFile = path.join(tmpDir, `${raw.video_id}.props.json`);
  const outputMp4 = path.join(outDir, `${raw.video_id}.mp4`);
  fs.writeFileSync(propsFile, JSON.stringify(props, null, 2), "utf8");

  console.log(`Rendering ${raw.video_id} -> ${outputMp4}`);
  try {
    execFileSync(
      process.platform === "win32" ? "npx.cmd" : "npx",
      [
        "remotion",
        "render",
        "src/index.ts",
        "TermiteCard",
        outputMp4,
        `--props=${propsFile}`,
      ],
      { stdio: "inherit" }
    );
  } finally {
    if (fs.existsSync(propsFile)) fs.unlinkSync(propsFile);
  }
}
