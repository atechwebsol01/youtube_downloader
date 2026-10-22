"""
OLD METHOD 1 (about 2010 to mid-2021): the get_video_info endpoint.

HISTORICAL DEMONSTRATION. THIS NO LONGER WORKS, AND THAT IS THE LESSON.

For years YouTube had a hidden web address that answered one question:
"tell me everything about video X". You sent it a video ID and got back a
long, URL-encoded blob containing the title and a list of direct download
links. Early youtube-dl, pytube and countless blog tutorials used it.

In mid-2021 YouTube switched it off. Run this file to see what it says today.

Uses only Python's standard library, so no pip install is needed:
    python old_methods/01_get_video_info.py
"""

import urllib.error
import urllib.parse
import urllib.request

VIDEO_ID = "BaW_jenozKc"  # a short test video made by the youtube-dl developers

query = urllib.parse.urlencode({"video_id": VIDEO_ID})
url = f"https://www.youtube.com/get_video_info?{query}"
print(f"Asking the old endpoint:\n  {url}\n")

try:
    with urllib.request.urlopen(url, timeout=20) as response:
        body = response.read().decode("utf-8", errors="replace")
        print(f"HTTP {response.status}: YouTube answered.")
        fields = urllib.parse.parse_qs(body)
        if "url_encoded_fmt_stream_map" in fields:
            print("It still contains a stream map. Surprising!")
        else:
            print("...but there is no list of download links in the reply.")
            print(f"First 200 characters: {body[:200]!r}")
except urllib.error.HTTPError as error:
    print(f"HTTP {error.code} {error.reason}")
    print("The endpoint is gone. Every tool that depended on it broke on the")
    print("same day, and the fix was to rewrite how the tools found videos.")
except urllib.error.URLError as error:
    print(f"Could not connect at all ({error.reason}). Check your internet.")
