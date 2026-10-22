# YouTube Downloader: a Python learning project

> ## ⚠️ Read this first: educational use only
>
> This project exists **only to teach Python**: how to use a third-party
> library, split code into modules, read command-line arguments and handle
> errors. It is not a product and must not be treated as one.
>
> - **Only download videos you have the right to keep:** your own uploads,
>   public-domain videos, videos under a licence that allows it (for example
>   Creative Commons), or videos you have written permission for.
> - **YouTube's Terms of Service forbid downloading** except where YouTube
>   itself offers it (such as a Download button) or with prior written
>   permission. Using this tool on other videos may break those terms and
>   copyright law, including Nigeria's Copyright Act 2022.
> - **Never upload this project to GitHub**, GitLab or any public code host,
>   and **never deploy it to a server or website**. Keep it on your own
>   computer. TUTORIAL.md, section 1, explains why.
> - **Never share, sell or re-upload anything you download.**
> - No warranty. The authors accept no responsibility for how it is used.
>   This is not legal advice.

## What is in this folder

| File                 | What it is                                                                |
| -------------------- | ------------------------------------------------------------------------- |
| `main.py`          | The program you run. Reads your answers and shows progress.               |
| `downloader.py`    | The "engine" that talks to the yt-dlp library.                            |
| `helpers.py`       | Small functions that format numbers for display.                          |
| `requirements.txt` | The list of libraries pip should install.                                 |
| `old_methods/`     | Two scripts showing how downloading used to work, and how it fails today. |
| `TUTORIAL.md`      | **The full guide.** Start here if you are a student.                |

## Quick start (Windows)

```powershell
python -m venv .venv                          # 1. make a private box for libraries
.venv\Scripts\activate                        # 2. step into it
python -m pip install -r requirements.txt     # 3. install yt-dlp (about 6.5 MB)
winget install --id Gyan.FFmpeg.Essentials -e # 4. ffmpeg, needed for video (about 110 MB)
python main.py                                # 5. run it and answer the questions
```

You also need **Deno** or **Node.js 22+** installed. Close and reopen the
terminal after installing anything with winget. See TUTORIAL.md, section 3,
for every step explained, plus macOS and Linux commands.

Try it on a Creative Commons film, _Big Buck Bunny_ by the Blender Foundation:

```powershell
python main.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --info
```

```powershell
python main.py
```
