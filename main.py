"""
main.py - the "front door" of the project: the part you actually run.

    python main.py                      asks you questions, one at a time
    python main.py LINK                 best video up to 720p
    python main.py LINK --audio         sound only
    python main.py LINK --quality 360   smaller file, less data
    python main.py LINK --info          show details, download nothing
    python main.py LINK --verbose       also show yt-dlp's own messages
    python main.py --help               list every option

This file deals with people: reading what they typed and printing results.
The real work is done by downloader.py, which this file imports.

EDUCATIONAL USE ONLY - read README.md before running anything in this folder.
"""

import argparse
import sys
from pathlib import Path

import downloader
from helpers import format_bytes, format_duration, progress_bar

DISCLAIMER = """
==============================================================================
  LEARNING PROJECT - EDUCATIONAL USE ONLY
  Only download videos you own, videos in the public domain, videos under a
  licence that allows it (e.g. Creative Commons), or with written permission.
  Do not share downloads. Do not upload this project to GitHub or any server.
==============================================================================
"""


def parse_arguments() -> argparse.Namespace:
    """Read the words typed after `python main.py` on the command line."""
    parser = argparse.ArgumentParser(
        description="A local YouTube downloader, built for learning Python.",
        epilog="Educational use only. See README.md.",
    )
    parser.add_argument("url", nargs="?",
                        help="the YouTube link (leave it out to be asked)")
    parser.add_argument("-a", "--audio", action="store_true",
                        help="download the sound only")
    parser.add_argument("-q", "--quality", type=int, default=720,
                        choices=downloader.QUALITY_CHOICES,
                        help="highest picture height in pixels (default: 720)")
    parser.add_argument("-o", "--output", type=Path,
                        default=downloader.DEFAULT_OUTPUT_DIR,
                        help="folder to save into (default: downloads)")
    parser.add_argument("--info", action="store_true",
                        help="show the video's details without downloading")
    parser.add_argument("-v", "--verbose", action="store_true",
                        help="show yt-dlp's own messages (useful when debugging)")
    return parser.parse_args()


def ask_questions(args: argparse.Namespace) -> None:
    """Interactive mode: fill in the answers the user did not type."""
    args.url = input("Paste a YouTube link: ").strip()
    choice = input("Video or audio only? [v/a] (default v): ").strip().lower()
    args.audio = choice.startswith("a")
    if not args.audio:
        answer = input(f"Highest quality {downloader.QUALITY_CHOICES} "
                       f"(default 720): ").strip()
        if answer.isdigit() and int(answer) in downloader.QUALITY_CHOICES:
            args.quality = int(answer)


def show_summary(info: dict) -> None:
    """Print the most useful details from yt-dlp's big info dictionary."""
    # A set {...} removes duplicates. vcodec "none" means "no moving picture":
    # that skips audio-only streams and the tiny storyboard thumbnails.
    heights = sorted({f["height"] for f in info.get("formats", [])
                      if f.get("height") and f.get("vcodec") != "none"})
    qualities = ", ".join(f"{h}p" for h in heights) or "unknown"

    print(f"  Title    : {info.get('title')}")
    print(f"  Channel  : {info.get('uploader') or info.get('channel')}")
    print(f"  Length   : {format_duration(info.get('duration'))}")
    print(f"  Licence  : {info.get('license') or 'not stated (assume all rights reserved)'}")
    print(f"  Qualities: {qualities}")


def show_progress(status: dict) -> None:
    """
    A "hook": yt-dlp calls this function many times a second while it
    downloads, passing a dictionary that describes the progress so far.
    """
    if status["status"] == "downloading":
        done = status.get("downloaded_bytes") or 0
        total = status.get("total_bytes") or status.get("total_bytes_estimate")
        line = f"  {format_bytes(done)}"
        if total:
            line = f"  {progress_bar(done / total)} {done / total:6.1%} of {format_bytes(total)}"
        if status.get("speed"):
            line += f"  {format_bytes(status['speed'])}/s"
        # \r jumps back to the start of the line, so each update overwrites
        # the last one instead of filling the screen.
        print("\r" + line.ljust(70), end="", flush=True)
    elif status["status"] == "finished":
        print(f"\r  {progress_bar(1)} 100.0%  part done".ljust(71))


def explain(error: Exception) -> str:
    """Tidy up a yt-dlp error message for printing."""
    return str(error).removeprefix("ERROR: ")


def main() -> int:
    """Run the program. The number returned becomes the exit code."""
    args = parse_arguments()
    print(DISCLAIMER)

    if not downloader.javascript_runtime_available():
        print("  Warning: neither Deno nor Node.js was found. YouTube now needs one")
        print("  of them, so expect few or no formats. See TUTORIAL.md, section 3.\n")

    if args.url is None:
        ask_questions(args)
    if not args.url:
        print("No link given, so there is nothing to do.")
        return 1

    print("Fetching video details (no download yet)...\n")
    try:
        info = downloader.fetch_info(args.url, args.verbose)
    except downloader.DownloadError as error:
        print(f"Could not read that video:\n  {explain(error)}")
        return 1

    show_summary(info)
    if args.info:
        return 0

    if not downloader.ffmpeg_available():
        print("\n  Note: ffmpeg is not installed. Most YouTube videos now need it,")
        print("  because picture and sound arrive separately and must be joined.")
        print("  Audio-only still works, saved as .m4a instead of .mp3.")

    answer = input("\nDo you have the right to keep a copy of this video? [y/N]: ")
    if answer.strip().lower() not in ("y", "yes"):
        print("Cancelled. Nothing was downloaded.")
        return 0

    print()
    try:
        saved_to = downloader.download(info, args.output, args.audio,
                                       args.quality, show_progress, args.verbose)
    except downloader.DownloadError as error:
        print(f"\nThe download failed:\n  {explain(error)}")
        return 1

    print(f"\nSaved to: {saved_to.resolve()}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\n\nStopped (Ctrl+C). Any leftover .part file can be deleted.")
        sys.exit(130)
