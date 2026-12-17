"""Read a UTF-8 SRT and optionally inspect the matching local MP4 or MOV."""
import argparse
import html
import json
import math
from pathlib import Path
import re
import shutil
import subprocess
import sys


STAMP = r"([0-9]{2}:[0-5][0-9]:[0-5][0-9],[0-9]{3})"
TIMING = re.compile(STAMP + r"[ \t]+-->[ \t]+" + STAMP)
TAG = re.compile(r"</?(?:i|u|b|font)(?:\s+[^>]*)?>", re.I)


def milliseconds(stamp):
    h, m, s, ms = map(int, re.split("[:,]", stamp))
    return ((h * 60 + m) * 60 + s) * 1000 + ms


def positive_seconds(value):
    seconds = float(value)
    if not math.isfinite(seconds) or seconds <= 0:
        raise ValueError("expected a positive, finite duration")
    return seconds


def check_srt(text, duration=None):
    """Return the block count, errors and human review prompts without quoting lines."""
    text = text.replace("\r\n", "\n").replace("\r", "\n").strip()
    if not text:
        return 0, ["empty caption file"], []

    blocks = re.split(r"\n(?:[ \t]*\n)+", text)
    errors, review = [], []
    end_so_far = 0
    for n, block in enumerate(blocks, 1):
        lines = block.splitlines()
        if lines[0].strip() != str(n):
            errors.append(f"block {n} needs the number {n} on its own line")
        timing = TIMING.fullmatch(lines[1].strip()) if len(lines) > 1 else None
        if not timing:
            errors.append(f"block {n} needs HH:MM:SS,mmm --> HH:MM:SS,mmm")
            continue

        start, end = map(milliseconds, timing.groups())
        where = f"block {n} at {timing.group(1)}"
        if end <= start:
            errors.append(f"{where} must end after it starts")
        if start < end_so_far:
            errors.append(f"{where} overlaps a previous cue or is out of order")
        end_so_far = max(end_so_far, end)
        if duration is not None and end / 1000 > duration:
            errors.append(f"{where} ends at {end / 1000:.3f}s, beyond the {duration:g}s limit")

        body = lines[2:]
        if any("-->" in line for line in body):
            errors.append(f"{where} contains an arrow in the text. Check for a missing blank line")
        visible = html.unescape(TAG.sub("", " ".join(body)))
        characters = len(" ".join(visible.split()))
        if not characters:
            errors.append(f"{where} has no caption text")
        if len(body) > 2:
            review.append(f"{where} has {len(body)} lines. Check the frame at phone size")
        if end > start:
            speed = characters * 1000 / (end - start)
            if speed > 20 or end - start < 350:
                review.append(f"{where} shows {characters} characters for "
                              f"{(end - start) / 1000:.3f}s ({speed:.1f} per second)")
    return len(blocks), errors, review


def probe(path):
    """Ask ffprobe only for local movie metadata. No shell, decoding or remote URLs."""
    if path.suffix.lower() not in {".mp4", ".mov"} or not path.is_file():
        raise ValueError("--video needs a local .mp4 or .mov file")
    executable = shutil.which("ffprobe")
    if not executable:
        raise ValueError("ffprobe unavailable. Supply --duration SECONDS instead of --video")
    result = subprocess.run(
        [executable, "-v", "error", "-protocol_whitelist", "file", "-f", "mov",
         "-show_entries", "format=duration:stream=codec_type,width,height,avg_frame_rate:"
         "stream_disposition=attached_pic", "-of", "json", str(path.resolve())],
        stdin=subprocess.DEVNULL, capture_output=True, timeout=30, check=False,
    )
    if result.returncode:
        raise ValueError("ffprobe could not read this movie")
    try:
        data = json.loads(result.stdout)
        streams = data["streams"]
        video = next(s for s in streams if s["codec_type"] == "video"
                     and not s.get("disposition", {}).get("attached_pic"))
        duration = positive_seconds(data["format"]["duration"])
        width, height = int(video["width"]), int(video["height"])
        if min(width, height) <= 0:
            raise ValueError
        audio = sum(s["codec_type"] == "audio" for s in streams)
    except (AttributeError, KeyError, StopIteration, TypeError, ValueError, OverflowError):
        raise ValueError("expected a video stream with dimensions and a movie duration") from None
    print(f"Stored image {width}x{height}, average fps {video.get('avg_frame_rate', 'unknown')}, "
          f"audio streams {audio}, movie duration {duration:g}s")
    if not audio:
        print("REVIEW  No audio stream. Confirm the cut is intentionally silent.")
    return duration


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("captions", type=Path, help="numbered UTF-8 SubRip file")
    options = parser.add_mutually_exclusive_group()
    options.add_argument("--duration", type=positive_seconds, metavar="SECONDS",
                         help="last allowed caption end, in seconds")
    options.add_argument("--video", type=Path, help="use the movie duration from ffprobe")
    args = parser.parse_args(argv)
    try:
        text = args.captions.read_text(encoding="utf-8-sig")
        duration = probe(args.video) if args.video else args.duration
    except UnicodeError:
        print("Cannot read captions as UTF-8.", file=sys.stderr)
        return 2
    except (ValueError, OSError, subprocess.TimeoutExpired) as exc:
        print(f"Cannot run check. {exc}", file=sys.stderr)
        return 2

    count, errors, review = check_srt(text, duration)
    limit = "duration unchecked" if duration is None else f"end limit {duration:g}s"
    summary = [(count, "caption block"), (len(errors), "error"), (len(review), "reading prompt")]
    labels = [f"{n} {label}{'' if n == 1 else 's'}" for n, label in summary]
    print(", ".join([*labels, limit]) + ".")
    for message in errors:
        print("ERROR  ", message)
    for message in review:
        print("REVIEW ", message)
    print("Watch the export for wording, sync, privacy and readability. Listen to each join.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
