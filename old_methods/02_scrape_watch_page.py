"""
OLD METHOD 2 (about 2020 to 2025): read the links straight out of the page.

HISTORICAL DEMONSTRATION. THIS NO LONGER WORKS, AND THAT IS THE LESSON.

After get_video_info disappeared (see 01_get_video_info.py), tools fell back
to the ordinary watch page, the same HTML your browser loads. Buried in it
is a big JSON object called ytInitialPlayerResponse. Inside that, under
"streamingData", there used to be a list of formats, each with either:

  - a plain "url" you could download straight away, or
  - a scrambled "signatureCipher" that had to be unscrambled first, using
    functions copied out of YouTube's player JavaScript (base.js).

Run this file to see what that same place holds today.

Uses only Python's standard library, so no pip install is needed:
    python old_methods/02_scrape_watch_page.py

Warning for mobile data: this downloads the watch page, which is over 1 MB.
"""

import json
import urllib.error
import urllib.request

VIDEO_ID = "aqz-KE-bpKQ"  # Big Buck Bunny, Blender Foundation, Creative Commons
MARKER = "ytInitialPlayerResponse = "

request = urllib.request.Request(
    f"https://www.youtube.com/watch?v={VIDEO_ID}",
    # Pretend to be a normal browser, as the old scrapers did.
    headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)",
             "Accept-Language": "en-GB,en;q=0.9"},
)

print(f"Downloading the watch page for {VIDEO_ID}...")
try:
    with urllib.request.urlopen(request, timeout=60) as response:
        html = response.read().decode("utf-8", errors="replace")
except urllib.error.URLError as error:
    raise SystemExit(f"Could not load the page: {error}")
print(f"Got {len(html):,} characters of HTML.\n")

# Step 1: find the JSON object inside the HTML.
start = html.find(MARKER)
if start == -1:
    raise SystemExit("The marker is missing: YouTube has changed the page again.")

# raw_decode reads one complete JSON object starting at a position and
# ignores whatever comes after it, so there is no need for a fragile regex.
player, _ = json.JSONDecoder().raw_decode(html, start + len(MARKER))
streaming = player.get("streamingData", {})

# Step 2: look at the formats, as the old tools did.
combined = streaming.get("formats", [])          # picture + sound together
adaptive = streaming.get("adaptiveFormats", [])  # picture OR sound

print(f"Combined formats (picture + sound): {len(combined)}")
print(f"Separate formats (picture or sound): {len(adaptive)}\n")

usable = 0
for fmt in combined + adaptive:
    if "url" in fmt:
        kind = "plain url"
        usable += 1
    elif "signatureCipher" in fmt:
        kind = "scrambled signatureCipher"
        usable += 1
    else:
        kind = "NO LINK AT ALL"
    label = fmt.get("qualityLabel") or "audio"
    print(f"  itag {fmt.get('itag'):>3}  {label:<9} {kind}")

print()
if usable == 0:
    print("Every format is described, but none comes with a link.")
if "serverAbrStreamingUrl" in streaming:
    print("Instead there is one 'serverAbrStreamingUrl'. This is SABR: the")
    print("player must hold a running conversation with YouTube's server,")
    print("which decides what to send next. A simple scraper cannot do that.")
