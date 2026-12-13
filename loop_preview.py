"""Turn the first three seconds into a 320-pixel-wide GIF."""
import argparse
from pathlib import Path
import shutil
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if not shutil.which("ffmpeg"):
        parser.error("Install FFmpeg and add it to PATH.")
    if not args.source.is_file():
        parser.error("Source file does not exist.")
    if args.output.suffix.lower() != ".gif":
        parser.error("Expected a .gif output file.")
    options = "-t 3 -vf fps=10,scale=320:-1".split()
    return subprocess.call([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-n",
        "-i", str(args.source.resolve()), *options, str(args.output.resolve())
    ])


if __name__ == "__main__":
    raise SystemExit(main())
