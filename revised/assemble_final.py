"""
Assemble the six synchronized Manim scenes and cleaned narration into
Professor_Quirk_Final.mp4 (1280x720, 30fps, H.264 + AAC).
"""

import os
import subprocess
import json

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MEDIA_DIR = os.path.join(BASE_DIR, "media", "videos")

SCENES = [
    os.path.join(MEDIA_DIR, "scene1", "720p30", "Scene1TheMysteryBegins.mp4"),
    os.path.join(MEDIA_DIR, "scene2", "720p30", "Scene2TheAverageSpeedTrap.mp4"),
    os.path.join(MEDIA_DIR, "scene3", "720p30", "Scene3SecantsBecomeTangents.mp4"),
    os.path.join(MEDIA_DIR, "scene4", "720p30", "Scene4UnderstandingTheLimit.mp4"),
    os.path.join(MEDIA_DIR, "scene5", "720p30", "Scene5RealLifeVelocity.mp4"),
    os.path.join(MEDIA_DIR, "scene6", "720p30", "Scene6TheFinalRevelation.mp4"),
]

CLEAN_WAV = os.path.join(BASE_DIR, "Professor_Quirk_Voiceover_Cleaned.wav")
BUILD_DIR = os.path.join(BASE_DIR, "build")
FINAL_MP4 = os.path.join(BUILD_DIR, "Professor_Quirk_Rebuilt.mp4")


def main() -> None:
    for path in SCENES + [CLEAN_WAV]:
        if not os.path.exists(path):
            raise FileNotFoundError(f"Missing required input: {path}")

    os.makedirs(BUILD_DIR, exist_ok=True)

    # Build ffmpeg filter_complex concat across all 6 video streams + cleaned WAV
    # Never overwrite an existing export; preserve every prior candidate.
    cmd = ["ffmpeg", "-n"]
    for s in SCENES:
        cmd.extend(["-i", s])
    cmd.extend(["-i", CLEAN_WAV])

    n_scenes = len(SCENES)
    v_inputs = "".join(f"[{i}:v]" for i in range(n_scenes))
    filter_complex = (
        f"{v_inputs}concat=n={n_scenes}:v=1:a=0[vcat];"
        f"[{n_scenes}:a]apad=whole_dur=331.62[aout]"
    )

    cmd.extend([
        "-filter_complex", filter_complex,
        "-map", "[vcat]",
        "-map", "[aout]",
        "-c:v", "libx264",
        "-preset", "medium",
        "-crf", "18",
        "-pix_fmt", "yuv420p",
        "-r", "30",
        "-c:a", "aac",
        "-b:a", "192k",
        "-ar", "44100",
        "-movflags", "+faststart",
        "-shortest",
        FINAL_MP4,
    ])

    print("Running ffmpeg merge...")
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print(res.stderr)
        raise RuntimeError("ffmpeg merge failed")

    probe = subprocess.run(
        ["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format", "-show_streams", FINAL_MP4],
        capture_output=True, text=True, check=True
    )
    info = json.loads(probe.stdout)
    fmt = info["format"]
    print(f"Exported: {FINAL_MP4}")
    print(f"Duration: {float(fmt['duration']):.2f}s | Size: {int(fmt['size'])/1e6:.2f} MB")
    for st in info["streams"]:
        print(f"  Stream {st['index']} ({st['codec_type']}): {st['codec_name']}",
              f"{st.get('width', '')}x{st.get('height', '')} {st.get('r_frame_rate', '')}".strip())


if __name__ == "__main__":
    main()
