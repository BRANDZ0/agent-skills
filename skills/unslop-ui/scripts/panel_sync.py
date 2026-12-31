"""Estimate constant visual delay from local silent panel motion. Requires FFmpeg."""
import argparse
import math
from pathlib import Path
import subprocess


def curve(path, fps):
    video = Path(path).resolve(strict=True)
    filters = f"fps={fps},crop=iw/2:ih*3/4,scale=32:32,format=gray"
    cmd = ["ffmpeg", "-nostdin", "-v", "error", "-protocol_whitelist", "file",
           "-i", str(video), "-an", "-vf", filters, "-frames:v", str(60 * fps + 1),
           "-f", "rawvideo", "-"]
    raw = subprocess.check_output(cmd)
    if len(raw) > 60 * fps * 1024:
        raise ValueError("Split clips longer than 60 seconds")
    return [sum(abs(x-y) for x, y in zip(raw[i-1024:i], raw[i:i+1024]))
            for i in range(1024, len(raw), 1024)]


def delay(ref, other, limit):
    n = min(len(ref), len(other))
    if n < 12:
        raise ValueError("Need at least 13 frames per clip")
    bound = min(limit, n // 4)
    candidates = []
    for shift in range(-bound, bound + 1):
        left, right = max(0, -shift), max(0, shift)
        size = n - abs(shift)
        a, b = ref[left:left+size], other[right:right+size]
        ma, mb = sum(a)/size, sum(b)/size
        denom = math.sqrt(sum((v-ma)**2 for v in a) * sum((v-mb)**2 for v in b))
        if denom:
            score = sum((x-ma)*(y-mb) for x, y in zip(a, b)) / denom
            candidates.append((score, shift))
    if not candidates:
        raise ValueError("No varying motion. Inspect the face crop and keyframes.")
    candidates.sort(reverse=True)
    score, shift = candidates[0]
    if len(candidates) < 2 or score - candidates[1][0] < 0.01 or score < 0.5:
        raise ValueError("Weak or ambiguous match. Check distinct peaks manually.")
    return shift, score


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rig")
    parser.add_argument("result")
    parser.add_argument("--fps", type=int, choices=range(1, 121), default=24, metavar="FPS")
    args = parser.parse_args()
    offset, confidence = delay(curve(args.rig, args.fps), curve(args.result, args.fps), args.fps)
    print(f"result delay {offset:+d} frames, correlation {confidence:.3f} at {args.fps} fps")
    print(f"trim rig {max(-offset, 0)} frames, result {max(offset, 0)} frames. Verify manually.")
