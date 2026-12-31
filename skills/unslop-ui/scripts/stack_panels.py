"""Stack trusted local clips as a silent 720x1280 review video with FFmpeg."""
import argparse
from pathlib import Path
import subprocess


def stack(paths, delays, output, fps):
    if len(paths) not in (2, 3) or len(paths) != len(delays):
        raise ValueError("Provide two or three panels and their relative delays")
    if not 1 <= fps <= 120 or any(abs(d) > fps * 60 for d in delays):
        raise ValueError("Check frame rate and delays")
    destination = Path(output).resolve()
    if destination.suffix.lower() != ".mp4" or destination.exists():
        raise ValueError("Choose a fresh MP4 path")
    heights = [640, 640] if len(paths) == 2 else [426, 428, 426]
    labels = ["Blender rig", "AI result", "Simulated BTS"]
    cmd = ["ffmpeg", "-nostdin", "-n", "-v", "error", "-filter_complex_threads", "1"]
    filters = []
    for i, path in enumerate(paths):
        cmd.extend(["-protocol_whitelist", "file", "-i", str(Path(path).resolve(strict=True))])
        h, trim = heights[i], delays[i] - min(delays)
        filters.append(f"[{i}:v]setpts=PTS-STARTPTS,fps={fps},trim=start_frame={trim},"
                       f"setpts=PTS-STARTPTS,scale=720:{h}:force_original_aspect_ratio=increase,"
                       f"crop=720:{h},setsar=1,format=yuv420p,"
                       f"drawtext=text='{labels[i]}':x=18:y=h-38:fontsize=20:"
                       f"fontcolor=white:box=1:boxcolor=black@0.55[p{i}]")
    filters.append("".join(f"[p{i}]" for i in range(len(paths))) +
                   f"vstack=inputs={len(paths)}:shortest=1[v]")
    subprocess.run(cmd + ["-filter_complex", ";".join(filters), "-map", "[v]", "-an",
                          "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
                          "-movflags", "+faststart", str(destination)], check=True)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("rig")
    p.add_argument("result")
    p.add_argument("output")
    p.add_argument("--bts")
    p.add_argument("--delay", type=int, default=0)
    p.add_argument("--bts-delay", type=int, default=0)
    p.add_argument("--fps", type=int, default=24)
    args = p.parse_args()
    clips, offsets = [args.rig, args.result], [0, args.delay]
    if args.bts:
        clips.append(args.bts)
        offsets.append(args.bts_delay)
    stack(clips, offsets, args.output, args.fps)
