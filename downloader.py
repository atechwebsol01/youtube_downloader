"""
downloader.py - the "engine" of the project.

Everything that talks to yt-dlp lives in this file. Notice that it never calls
print() or input(): it does the work and hands the results back to whoever
asked. That separation means main.py today, or a windowed app tomorrow, can
reuse exactly the same engine.

EDUCATIONAL USE ONLY - read README.md before running anything in this folder.
"""

import shutil
from pathlib import Path

import yt_dlp

# The names other files are meant to use. Python has no "export" keyword;
# __all__ is the closest thing it has (TUTORIAL.md, section 5 explains).
__all__ = [
    "DEFAULT_OUTPUT_DIR",
    "QUALITY_CHOICES",
    "DownloadError",
    "ffmpeg_available",
    "javascript_runtime_available",
    "fetch_info",
    "download",
]

# __file__ is the location of this very file, so downloads always land in
# the project folder, wherever the terminal happens to be.
DEFAULT_OUTPUT_DIR = Path(__file__).resolve().parent / "downloads"
QUALITY_CHOICES = [144, 240, 360, 480, 720, 1080]


class DownloadError(Exception):
    """
    Our own error type. yt-dlp can raise several different errors; this file
    catches them all and raises this one instead, so main.py only has to
    know about a single kind of error, and never has to import yt_dlp.
    """


class _SilentLogger:
    """
    yt-dlp reports what it is doing by calling .debug(), .info(), .warning()
    and .error() on a "logger" object. This one ignores all four: main.py
    shows its own progress, and real errors still reach main.py as a
    DownloadError exception. Run main.py with --verbose to see yt-dlp's own
    messages instead.
    """

    def debug(self, message):
        pass

    def info(self, message):
        pass

    def warning(self, message):
        pass

    def error(self, message):
        pass


def ffmpeg_available() -> bool:
    """Is the ffmpeg program installed and findable on the PATH?"""
    return shutil.which("ffmpeg") is not None


def javascript_runtime_available() -> bool:
    """Is Deno or Node.js installed? YouTube needs one of them (see below)."""
    return bool(_javascript_runtimes())


def _javascript_runtimes() -> dict:
    """
    Work out which JavaScript programs yt-dlp is allowed to use.

    Since November 2025 yt-dlp needs a JavaScript runtime to solve the puzzles
    YouTube hides in its player code. It looks for Deno by default, so if you
    only have Node.js installed it has to be told. The underscore at the start
    of this function's name means "private: only used inside this file".
    """
    runtimes = {}
    for program in ("deno", "node"):
        if shutil.which(program):
            runtimes[program] = {}
    return runtimes


def _base_options(verbose: bool) -> dict:
    """Settings shared by every YoutubeDL object this file creates."""
    options = {
        "noplaylist": True,   # a link containing &list=... still means one video
        "noprogress": True,   # main.py draws its own progress bar
    }
    if not verbose:
        options["quiet"] = True
        options["logger"] = _SilentLogger()
    runtimes = _javascript_runtimes()
    if runtimes:
        options["js_runtimes"] = runtimes
    return options


def fetch_info(url: str, verbose: bool = False) -> dict:
    """
    Ask YouTube about a video WITHOUT downloading it.

    Returns a dictionary of details: title, channel, duration, the list of
    available formats, and so on. process=False skips yt-dlp's
    format-choosing step; download() does that part later, which means the
    video page is only fetched once. On mobile data, that matters.
    """
    try:
        with yt_dlp.YoutubeDL(_base_options(verbose)) as ydl:
            info = ydl.extract_info(url, download=False, process=False)
    except yt_dlp.utils.YoutubeDLError as error:
        raise DownloadError(error) from error

    if info.get("_type", "video") != "video":
        raise DownloadError("That link is a playlist or channel. Paste a link to one video.")
    return info


def _choose_format(audio_only: bool, max_height: int, can_merge: bool) -> str:
    """
    Build a yt-dlp "format selector".

    It is a tiny rule language read from left to right, where "/" means
    "or, if that is not available". "+" means "download both and join them".
    """
    if audio_only:
        return "bestaudio[ext=m4a]/bestaudio/best"
    if can_merge:
        # Separate picture and sound streams, joined by ffmpeg afterwards.
        # vcodec^=avc1 means "the codec name starts with avc1", i.e. H.264,
        # the picture format that every phone and PC can play. m4a is AAC
        # sound, its partner.
        return (
            f"bestvideo[height<={max_height}][vcodec^=avc1]+bestaudio[ext=m4a]"
            f"/bestvideo[height<={max_height}]+bestaudio"
            f"/best[height<={max_height}]"
            f"/best"
        )
    # Without ffmpeg we can only take a single file that already contains
    # both picture and sound, if YouTube still offers one.
    return f"best[height<={max_height}]/best"


def _has_combined_format(info: dict) -> bool:
    """Does any format contain both picture AND sound in one file?"""
    return any(f.get("vcodec") != "none" and f.get("acodec") != "none"
               for f in info.get("formats", []))


def download(info: dict, output_dir: Path = DEFAULT_OUTPUT_DIR,
             audio_only: bool = False, max_height: int = 720,
             progress_hook=None, verbose: bool = False) -> Path:
    """
    Download the video described by `info` (the result of fetch_info) and
    return the path of the finished file.

    progress_hook is optional: a function yt-dlp will call again and again
    with a dictionary describing how the download is going.
    """
    can_merge = ffmpeg_available()
    if not can_merge and not audio_only and not _has_combined_format(info):
        raise DownloadError(
            "YouTube only offers this video as separate picture and sound "
            "streams, and joining them needs ffmpeg. Install ffmpeg "
            "(TUTORIAL.md, section 3) or choose audio only."
        )

    options = _base_options(verbose)
    options["format"] = _choose_format(audio_only, max_height, can_merge)
    options["outtmpl"] = str(output_dir / "%(title)s [%(id)s].%(ext)s")
    if progress_hook is not None:
        options["progress_hooks"] = [progress_hook]
    if can_merge and not audio_only:
        options["merge_output_format"] = "mp4"
    if can_merge and audio_only:
        options["postprocessors"] = [{
            "key": "FFmpegExtractAudio",
            "preferredcodec": "mp3",
            "preferredquality": "192",
        }]

    try:
        with yt_dlp.YoutubeDL(options) as ydl:
            result = ydl.process_ie_result(info, download=True)
    except yt_dlp.utils.YoutubeDLError as error:
        raise DownloadError(error) from error

    return Path(result["requested_downloads"][0]["filepath"])
