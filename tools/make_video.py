"""Turns a folder of slideshow PNGs (1.png, 2.png, ...) into a vertical MP4 for
YouTube Shorts / TikTok: 1080x1920, H.264, each slide held with a gentle zoom
and a short crossfade between slides. The hook slide stays a little longer.

usage: python3 make_video.py <slides_folder> <out.mp4>
"""
import subprocess
import sys
from pathlib import Path

HOLD = 2.6      # seconds per slide
HOOK = 3.2      # first slide, so people can read the hook
FADE = 0.35     # crossfade length
FPS = 30


def build(folder: Path, out: Path):
    slides = sorted(folder.glob("*.png"), key=lambda p: int(p.stem))
    if not slides:
        sys.exit(f"no slides in {folder}")
    durs = [HOOK] + [HOLD] * (len(slides) - 1)

    args = ["ffmpeg", "-y", "-loglevel", "error"]
    for s, dur in zip(slides, durs):
        args += ["-i", str(s)]  # one still frame; zoompan below stretches it to the slide's length

    parts = []
    for i, dur in enumerate(durs):
        frames = int((dur + FADE) * FPS)
        # slow 4% push-in so the video feels alive
        parts.append(
            f"[{i}:v]scale=1080:1920,setsar=1,"
            f"zoompan=z='1+0.04*on/{frames}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
            f":d={frames}:s=1080x1920:fps={FPS},format=yuv420p[v{i}]"
        )
    last, offset = "v0", durs[0]
    for i in range(1, len(slides)):
        parts.append(f"[{last}][v{i}]xfade=transition=fade:duration={FADE}:offset={offset:.2f}[x{i}]")
        last, offset = f"x{i}", offset + durs[i]
    graph = ";".join(parts)

    args += ["-filter_complex", graph, "-map", f"[{last}]",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
             "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-r", str(FPS), str(out)]
    subprocess.run(args, check=True)


if __name__ == "__main__":
    build(Path(sys.argv[1]), Path(sys.argv[2]))
    print("made", sys.argv[2])
