"""Read-only PCM WAV triage. Exit 1 on review flags, 2 on input errors."""
import argparse
import hashlib
import json
import math
import wave


def inspect(path, loop=False):
    with wave.open(str(path), "rb") as src:
        channels, width, rate, frames, codec, _ = src.getparams()
        if codec != "NONE" or width not in (1, 2, 3, 4) or not frames or not rate:
            raise ValueError("Expected nonempty integer PCM WAV")
        scale = 1 << (8 * width - 1)
        digest = hashlib.sha256()
        digest.update(f"{channels}/{width}/{rate}/".encode())
        first, last = [None] * channels, [None] * channels
        peaks, sums, steps = [0] * channels, [0] * channels, [0] * channels
        rails = read = 0
        while read < frames:
            data = src.readframes(min(8192, frames - read))
            if not data or len(data) % (channels * width):
                raise ValueError("Truncated PCM data")
            digest.update(data)
            read += len(data) // (channels * width)
            for i in range(0, len(data), width):
                c = (i // width) % channels
                x = data[i] - 128 if width == 1 else int.from_bytes(data[i:i+width], "little", signed=True)
                peaks[c] = max(peaks[c], abs(x))
                sums[c] += x
                rails += x in (-scale, scale - 1)
                if first[c] is None:
                    first[c] = x
                else:
                    steps[c] += abs(last[c] - x)
                last[c] = x

    flags = []
    if not all(peaks):
        flags.append("silent channel")
    if rails:
        flags.append("full-scale samples, inspect for clipping")
    dc = [s / (scale * frames) for s in sums]
    if any(abs(x) > 0.01 for x in dc):
        flags.append("mean exceeds 1% of full scale")
    report = dict(path=str(path), rate_hz=rate, channels=channels, bits=width*8,
                  seconds=frames/rate, full_scale_samples=rails, mean=dc,
                  sample_peak_dbfs=[round(20*math.log10(p/scale), 3) if p else None for p in peaks],
                  pcm_sha256=digest.hexdigest(), review=flags)
    if loop:
        jumps = [abs(a-b) for a, b in zip(first, last)]
        report["wrap_step"] = [x / scale for x in jumps]
        if any(x > max(0.01 * scale, 6 * s / max(1, frames-1)) for x, s in zip(jumps, steps)):
            flags.append("unusual loop boundary step")
    return report


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+")
    parser.add_argument("--loop", action="store_true")
    args = parser.parse_args()
    seen, reports, failed = {}, [], False
    for path in args.files:
        try:
            row = inspect(path, args.loop)
            key = row["pcm_sha256"]
            if key in seen:
                row["review"].append("identical PCM to " + seen[key])
            seen.setdefault(key, path)
        except (OSError, EOFError, wave.Error, ValueError) as exc:
            failed = True
            row = dict(path=path, error=str(exc) or "Unreadable WAV")
        reports.append(row)
    print(json.dumps(reports, indent=2))
    return 2 if failed else int(any(r["review"] for r in reports))


if __name__ == "__main__":
    raise SystemExit(main())
