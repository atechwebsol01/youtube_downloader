"""
helpers.py - small formatting functions used by main.py.

Nothing in this file knows anything about YouTube. These are plain "utility"
functions that turn raw numbers into text a person can read. Keeping them in
their own module means any other project could import and reuse them.

EDUCATIONAL USE ONLY - read README.md before running anything in this folder.
"""


def format_bytes(size: float | None) -> str:
    """Turn a number of bytes into readable text, e.g. 4404019 -> '4.2 MB'."""
    if size is None:
        return "unknown size"
    for unit in ("B", "KB", "MB", "GB"):
        if size < 1024:
            return f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} TB"


def format_duration(seconds: float | None) -> str:
    """Turn a number of seconds into clock text, e.g. 3725 -> '1:02:05'."""
    if seconds is None:
        return "unknown"
    seconds = int(seconds)
    hours, remainder = divmod(seconds, 3600)
    minutes, secs = divmod(remainder, 60)
    if hours:
        return f"{hours}:{minutes:02d}:{secs:02d}"
    return f"{minutes}:{secs:02d}"


def progress_bar(fraction: float, width: int = 20) -> str:
    """Draw a text progress bar, e.g. 0.5 -> '[##########----------]'."""
    fraction = max(0.0, min(1.0, fraction))
    filled = int(width * fraction)
    return "[" + "#" * filled + "-" * (width - filled) + "]"
