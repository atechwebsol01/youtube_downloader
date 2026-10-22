# Build a YouTube Downloader in Python: A Student's Guide

*Written in September 2026 for Python students. Tested with Python 3.14,
yt-dlp 2026.8.19 and Node.js 22 on Windows 11.*

*YouTube changes how it works every few weeks, so the setup steps (section 3)
and the history (section 9) will slowly go out of date. The Python lessons in
sections 5 to 7 will not.*

---

## Contents

1. [Disclaimer: read this before anything else](#1-disclaimer-read-this-before-anything-else)
2. [What you are building, and how it works](#2-what-you-are-building-and-how-it-works)
3. [Setting up your computer](#3-setting-up-your-computer)
4. [The project files](#4-the-project-files)
5. [Python words explained: import, "export" and friends](#5-python-words-explained-import-export-and-friends)
6. [Every library explained](#6-every-library-explained)
7. [The code, explained piece by piece](#7-the-code-explained-piece-by-piece)
8. [Running the program](#8-running-the-program)
9. [How the methods have changed, and why the old ones stopped working](#9-how-the-methods-have-changed-and-why-the-old-ones-stopped-working)
10. [When things go wrong](#10-when-things-go-wrong)
11. [Exercises](#11-exercises)
12. [Video words glossary](#12-video-words-glossary)
13. [Further reading](#13-further-reading)

---

## 1. Disclaimer: read this before anything else

**This project exists to teach Python.** Downloading videos is the example we
use to practise with real, working code. It is not the goal. By the end you
should understand modules, imports, third-party libraries, command-line
arguments, callbacks and error handling. Those skills are what you keep.

### 1.1 What you may download

Only these:

- videos **you uploaded yourself**;
- videos in the **public domain**;
- videos under a **licence that allows copying**, such as Creative Commons.
  The program prints each video's licence on a `Licence:` line. If it says
  *not stated*, assume all rights are reserved;
- videos whose owner has given you **written permission**.

Anything else, leave alone.

### 1.2 The rules that apply to you

**YouTube's Terms of Service.** They say you may not "access, reproduce,
download, distribute, transmit, broadcast, display, sell, license, alter,
modify or otherwise use any part of the Service or any Content" except as
YouTube specifically permits (for example with its own Download button), with
prior written permission from YouTube and the rights holders, or as the law
allows. They also forbid accessing YouTube "using any
automated means (such as robots, botnets or scrapers)" without permission. A
downloader is an automated tool, so even with a Creative Commons video you are
bending YouTube's own rules. That is one more reason this project stays small,
private and on your own machine.

**Copyright law.** In Nigeria, the **Copyright Act 2022** protects films,
music and broadcasts, and copying or sharing them without permission is
infringement. **Section 50** of the Act also prohibits getting around
"technological protection measures" (the digital locks rights holders put on
content) and dealing in tools made mainly for that purpose. Most countries
have similar laws, for example section 1201 of the US Digital Millennium
Copyright Act (DMCA).

**This is not legal advice.** If you are unsure whether you may download
something, you may not.

### 1.3 Why this project must never go on GitHub, or on any server

1. **It has happened before.** On 23 October 2020 the RIAA (the body that
   represents the big American record labels) sent GitHub a legal notice
   under the DMCA. GitHub took down **youtube-dl**, the best-known downloader
   of all. The RIAA argued that unscrambling YouTube's "rolling cipher"
   counted as breaking a copy-protection lock. GitHub put the project back on
   16 November 2020, but only after lawyers from the Electronic Frontier
   Foundation argued its case. A student's repository will not have lawyers
   arguing for it.
2. **In Germany it went further.** Sony, Warner and Universal took Uberspace,
   the company that merely *hosted* youtube-dl's website, to court in
   Hamburg. In 2023 the court ruled that hosting the tool was illegal because
   it gets around YouTube's technical protection. The site went offline in
   August 2023, and a higher court rejected Uberspace's appeal in November
   2024. Note who lost: not the authors, but a company that hosted their
   website.
3. **Publishing is distributing.** A public repository hands a download tool
   to anyone who finds it, with your name and account attached.
4. **Your GitHub account is your CV.** Employers look at it. Takedown notices
   and disabled repositories are not what you want them to find.
5. **Servers do not work anyway.** YouTube regularly challenges traffic from
   data-centre IP addresses (the kind every server and cloud host uses) with
   the message
   *"Sign in to confirm you're not a bot"*. And public "YouTube to MP3"
   websites are exactly what record labels sue: YouTube-mp3.org, once one of
   the most visited sites of its kind, shut down in 2017 after being sued by
   record labels.
6. **Accidents happen.** One careless `git add .` would publish your
   `downloads/` folder too. Then *you* are distributing copyrighted videos.

If you want to show someone this project, run it on your own computer in
front of them, or record your screen.

### 1.4 Legal ways to watch offline

- **YouTube Premium** lets you save videos inside the YouTube app.
- **YouTube Studio** lets creators download their *own* uploads.
- YouTube's search **Filters → Features → Creative Commons** finds videos
  licensed for reuse.
- The **Internet Archive** (archive.org) and **Wikimedia Commons** host large
  collections of public-domain and freely licensed video.

### 1.5 No warranty

This code is provided as it is, for teaching. It *will* stop working one day
(section 9 explains why that is guaranteed). The authors accept no
responsibility for how it is used.

---

## 2. What you are building, and how it works

### 2.1 The finished program

A command-line program. You run it in a terminal, paste a link, and it saves
the video (or just its sound) into a `downloads` folder. Here is a real
session, using *Big Buck Bunny*, a short film released by the Blender
Foundation under a Creative Commons licence:

```text
> python main.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --info

==============================================================================
  LEARNING PROJECT - EDUCATIONAL USE ONLY
  Only download videos you own, videos in the public domain, videos under a
  licence that allows it (e.g. Creative Commons), or with written permission.
  Do not share downloads. Do not upload this project to GitHub or any server.
==============================================================================

Fetching video details (no download yet)...

  Title    : Big Buck Bunny 60fps 4K - Official Blender Foundation Short Film
  Channel  : Blender
  Length   : 10:35
  Licence  : Creative Commons Attribution license (reuse allowed)
  Qualities: 144p, 240p, 360p, 480p, 720p, 1080p, 1440p, 2160p
```

### 2.2 What really happens when you "download a YouTube video"

A YouTube video is **not one file sitting on a server** waiting to be copied.
Here is what happens behind the scenes:

```text
 YOU                main.py              downloader.py          yt-dlp + YouTube
  |   paste link      |                       |                        |
  |------------------>|   fetch_info(url)     |                        |
  |                   |---------------------->|  1. ask YouTube about   |
  |                   |                       |     the video, posing   |
  |                   |                       |     as a YouTube app    |
  |                   |                       |<-----------------------|
  |                   |                       |  2. solve JavaScript    |
  |                   |                       |     puzzles (Deno/Node) |
  |                   |   info dictionary     |  3. get ~40 formats     |
  |   title, licence  |<----------------------|                        |
  |<------------------|                       |                        |
  |   "y"             |   download(info)      |                        |
  |------------------>|---------------------->|  4. pick best picture   |
  |                   |                       |     and best sound      |
  |   progress bar    |<- - - hook calls - - -|  5. download both       |
  |<------------------|                       |  6. ffmpeg joins them   |
  |   "Saved to ..."  |   path of the file    |     into one .mp4       |
  |<------------------|<----------------------|                        |
```

1. **Ask.** yt-dlp contacts YouTube the way one of YouTube's own apps would.
   (Each app is called a *client*: web browser, Android, TV and so on.)
2. **Solve the puzzles.** YouTube's answer comes locked behind small
   JavaScript puzzles, written to stop exactly this kind of program. yt-dlp
   hands them to a JavaScript engine (Deno or Node.js) to solve.
3. **Read the formats.** The answer describes dozens of *formats*: the same
   video at every size, in several codecs, with picture and sound **stored
   separately**.
4. **Choose.** Our code picks the best picture up to your chosen quality, plus
   the best sound.
5. **Download** both streams.
6. **Join.** A separate program, **ffmpeg**, merges them into one `.mp4` file.

### 2.3 Why use a library instead of writing it ourselves?

Section 9 walks through every do-it-yourself method from the last twenty
years. All of them are broken. We use **yt-dlp**, an open-source library with
hundreds of contributors who usually repair it within days each time YouTube
changes something. That is a real-world lesson in itself: sometimes the most
professional decision is to *not* write the code yourself.

---

## 3. Setting up your computer

### 3.1 Before you start: how much data this costs

If you are on mobile data, check these figures first. Sizes were measured in
September 2026.

| What | Approximate download |
|---|---|
| yt-dlp and its helper packages (pip) | about 6.5 MB |
| ffmpeg, "essentials" build for Windows | about 110 MB |
| Deno (skip it if you already have Node.js 22 or newer) | about 43 MB |
| Checking one video (the `--info` step) | 1 to 2 MB; the YouTube page alone is about 1.3 MB |

And for the 10½-minute *Big Buck Bunny*:

| Quality | Picture | + Sound | Total |
|---|---|---|---|
| Sound only (`--audio`) | – | 10.3 MB | **10.3 MB** |
| 144p | 4.3 MB | 10.3 MB | **14.6 MB** |
| 360p | 18.3 MB | 10.3 MB | **28.6 MB** |
| 480p | 28.2 MB | 10.3 MB | **38.5 MB** |
| 720p (60 frames per second) | 150.5 MB | 10.3 MB | **160.8 MB** |
| 1080p (60 frames per second) | 257.6 MB | 10.3 MB | **267.9 MB** |

Notice the jump between 480p and 720p. This film is 60 frames per second from
720p upwards, which means more than five times the data. On mobile data,
`--quality 480` is usually the sensible choice.

> **Why does the program show smaller numbers than this table?** These
> tables count 1 MB as 1,000,000 bytes, as YouTube and most download pages
> do. Our `format_bytes` function divides by 1024 instead, as Windows
> Explorer does. So the 10.3 MB sound file appears in the program as
> **9.8 MB**. Same file, two conventions. Strictly, the 1024-based unit is
> called a *mebibyte* (MiB), but almost nobody says that out loud.

### 3.2 Python 3.10 or newer

Open a terminal (on Windows: **Windows Terminal** or **PowerShell**) and type:

```powershell
python --version
```

You need **3.10 or newer**: yt-dlp requires it, and our code uses the
`float | None` type-hint style that arrived in 3.10.

If Windows says `'python' is not recognized`, install Python from
[python.org](https://www.python.org/downloads/) and **tick "Add python.exe to
PATH"** on the first screen of the installer. Windows also offers a `py`
command that works in most places `python` does.

### 3.3 Create a virtual environment

A **virtual environment** ("venv") is a private folder of libraries for one
project. Without one, every project on your computer shares one big pile of
libraries, and sooner or later two projects need different versions of the
same library and one of them breaks.

From inside the `youtube_downloader` folder:

```powershell
python -m venv .venv
```

- `python -m venv` means "run the `venv` module that comes with Python".
  The `-m` flag means "run a module as a program".
- `.venv` is the folder name. The dot at the front is a convention meaning
  "tooling, not your code".

Now **activate** it. This tells the terminal, "until I say otherwise, `python`
means the one inside `.venv`":

| Terminal | Command |
|---|---|
| Windows PowerShell | `.venv\Scripts\activate` |
| Windows Command Prompt | `.venv\Scripts\activate.bat` |
| macOS / Linux | `source .venv/bin/activate` |

When it works, your prompt starts with `(.venv)`. Type `deactivate` to leave.

> **PowerShell says "running scripts is disabled on this system"?** Run
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, then try again.
> Or skip activation completely and run the venv's Python directly:
> `.venv\Scripts\python.exe main.py`.

### 3.4 Install yt-dlp

```powershell
python -m pip install -r requirements.txt
```

- **pip** is Python's package installer ("pip installs packages"). It
  downloads libraries from **PyPI**, the Python Package Index at
  [pypi.org](https://pypi.org).
- `python -m pip` rather than plain `pip` guarantees you are using the pip
  that belongs to the Python currently active, so the library lands in
  `.venv` and not somewhere else.
- `-r requirements.txt` means "install everything listed in this file".

Apart from comments, the file contains one line: `yt-dlp[default]`. The
`[default]` part is called
an **extra**. It asks for yt-dlp *plus* its recommended companions, the most
important being **yt-dlp-ejs** (explained in section 6.3). On macOS and Linux
shells, square brackets have a special meaning, so if you ever type it by
hand, use quotes: `python -m pip install "yt-dlp[default]"`.

Check it worked:

```powershell
python -m yt_dlp --version
```

**Keep it updated.** When downloads start failing, the first fix is almost
always:

```powershell
python -m pip install -U -r requirements.txt
```

`-U` means "upgrade". This is also why `requirements.txt` does *not* pin a
version number, which is unusual. Normally professionals pin versions (for
example `yt-dlp==2026.8.19`) so the project behaves the same everywhere. Here,
an old version is guaranteed to stop working, so we always want the newest.

### 3.5 Install ffmpeg (needed for video)

**ffmpeg** is a free, open-source program for converting and combining video
and audio files. It is not a Python library, so pip cannot install it.
YouTube now sends picture and sound separately (section 9.5), and ffmpeg is
what joins them. Without it, only `--audio` works.

| System | Command |
|---|---|
| Windows | `winget install --id Gyan.FFmpeg.Essentials -e` |
| macOS (with Homebrew) | `brew install ffmpeg` |
| Ubuntu / Debian Linux | `sudo apt install ffmpeg` |

**Close the terminal and open a new one** afterwards. The installer adds
ffmpeg to your **PATH** (section 5.7), and terminals only read PATH when they
start. If you work in **VS Code**, close and reopen VS Code itself: its
built-in terminals inherit the PATH from when VS Code started. Then check:

```powershell
ffmpeg -version
```

### 3.6 Install a JavaScript runtime: Deno *or* Node.js

Since November 2025, yt-dlp needs a JavaScript engine to solve YouTube's
puzzles (section 9.8 tells that story). You will not write any JavaScript;
yt-dlp uses the engine behind the scenes. You need **one** of these:

- **Deno** (yt-dlp's recommendation, used automatically when found):

  | System | Command |
  |---|---|
  | Windows | `winget install --id DenoLand.Deno -e` |
  | macOS | `brew install deno` |
  | Linux | `curl -fsSL https://deno.land/install.sh \| sh` |

- **Node.js version 22 or newer.** If you already have it (many web
  developers do), skip Deno. Check with `node --version`. yt-dlp does not use
  Node on its own, but our `downloader.py` notices it and tells yt-dlp to use
  it.

Again, open a fresh terminal afterwards.

### 3.7 Check everything at once

```powershell
python --version            # 3.10 or newer
python -m yt_dlp --version  # a date, e.g. 2026.08.19
ffmpeg -version             # first line starts "ffmpeg version"
deno --version              # or: node --version  (v22 or newer)
```

---

## 4. The project files

```text
youtube_downloader/
├── main.py              the front door: reads what you type, prints results
├── downloader.py        the engine: the only file that talks to yt-dlp
├── helpers.py           small tools: turn numbers into readable text
├── requirements.txt     the shopping list for pip
├── README.md            short introduction and the disclaimer
├── TUTORIAL.md          this guide
└── old_methods/
    ├── 01_get_video_info.py     how it worked until 2021 (now: HTTP 410)
    └── 02_scrape_watch_page.py  how it worked until 2025 (now: no links)
```

Folders that appear once you start working:

| Folder | Where it comes from |
|---|---|
| `.venv/` | Created by `python -m venv .venv`. Holds your installed libraries. Never edit it by hand. |
| `__pycache__/` | Created by Python the first time a module is imported. Holds pre-compiled `.pyc` files so the next start is faster. Safe to delete. |
| `downloads/` | Created by yt-dlp the first time you download something. |

**Who imports whom:**

```text
             main.py
            /       \
   downloader.py   helpers.py
          |
       yt_dlp  ──uses──>  ffmpeg, Deno/Node (separate programs)
```

Arrows point one way only. `downloader.py` never imports `main.py`. This is
called **separation of concerns**: `main.py` deals with *people* (questions,
printing), `downloader.py` deals with *work* (talking to yt-dlp). If you later
build a window-based app, it can import `downloader.py` unchanged.

---

## 5. Python words explained: import, "export" and friends

### 5.1 Module, package, library, framework

| Word | Meaning | Example in this project |
|---|---|---|
| **Module** | Any single `.py` file. Its name is the file name without `.py`. | `helpers.py` is the module `helpers`. |
| **Package** | A folder of modules that Python treats as one importable unit. | `yt_dlp` is a folder containing hundreds of modules. |
| **Library** | General word for reusable code, usually written by someone else. It can be one module or many packages. | yt-dlp is a library. |
| **Framework** | A library that runs *your* code, rather than you running *its* code. | Django and Flask. Not used here, but our progress hook (section 5.7) is a small taste of the idea. |
| **Standard library** | The modules that come with Python, no install needed. Python is often called "batteries included" because of it. | `argparse`, `sys`, `pathlib`, `shutil`, `json`, `urllib` |
| **Third-party library** | Anything you install with pip. | `yt_dlp` |
| **Script** | A module you run directly, rather than import. | `main.py` |

A module can be both: `downloader.py` is imported by `main.py`, but you could
also give it a `__main__` block (section 5.6) and run it on its own.

### 5.2 `import`: the four shapes

```python
import downloader                    # 1. the whole module
from helpers import format_bytes     # 2. specific names from a module
import numpy as np                   # 3. with a nickname (not used in this project)
from helpers import *                # 4. every public name (avoid this)
```

1. **`import downloader`** loads the module and gives you one name,
   `downloader`. You reach inside with a dot: `downloader.fetch_info(...)`.
   The dot makes it obvious where each thing comes from, which is why
   `main.py` uses this style for our most important module.
2. **`from helpers import format_bytes, format_duration, progress_bar`** loads
   the module and copies just those names into your file, so you can write
   `format_bytes(...)` without a prefix. It is tidy for small, frequently used
   tools.
3. **`import numpy as np`** gives a module a shorter name. `as` also works
   with `from`: `from pathlib import Path as P`. It is used for long names or
   to avoid two names clashing.
4. **`from helpers import *`** copies *every public name* in. It is quick,
   but the reader can no longer tell where a name came from, and names can
   silently overwrite each other. Most style guides forbid it outside of
   quick experiments.

### 5.3 What Python actually does when it sees `import`

When `main.py` runs `import downloader`, Python:

1. **Checks its memory** (a dictionary called `sys.modules`). If `downloader`
   was already imported, it reuses that. Importing twice never runs the file
   twice.
2. **Searches for the file**, in the order given by the list `sys.path`:
   first the folder of the script you ran, then the standard library, then
   `site-packages` (inside `.venv`, which is where pip put yt-dlp). You can
   print the list:

   ```powershell
   python -c "import sys; print(*sys.path, sep='\n')"
   ```
3. **Runs the file from top to bottom, once.** Every `def` creates a function,
   every `NAME = value` creates a variable, every `import` inside it is
   processed in turn. This is also when `__pycache__` gets written.
4. **Binds the name** `downloader` in `main.py`, pointing to the finished
   module object.

**The classic beginner trap: name shadowing.** Because the script's own
folder is searched *first*, a file of yours with the same name as a library
**hides** the real library. Name your practice file `yt_dlp.py`, `json.py`,
`pathlib.py` or `pytube.py`, and `import yt_dlp` (etc.) will import *your*
file instead, producing baffling errors. Never give your files the names of
modules you use.

### 5.4 The order of imports

The official style guide, **PEP 8**, asks for three groups, separated by blank
lines, in this order. From `main.py`:

```python
import argparse                 # 1. standard library
import sys
from pathlib import Path

import downloader               # 2. third-party (none here in main.py)
from helpers import ...         # 3. our own modules
```

(`main.py` has no third-party imports; `downloader.py` shows all the groups
it uses: `shutil` and `pathlib`, then a blank line, then `yt_dlp`.) Python
does not enforce the order. People do, because it makes a file's dependencies
readable at a glance.

### 5.5 "Export": Python does not have it

If you have written JavaScript, you know this pattern:

```javascript
// helpers.js
export function formatBytes(size) { /* ... */ }
function secretHelper() { /* ... */ }        // not exported: private

// main.js
import { formatBytes } from "./helpers.js";
```

In JavaScript, nothing leaves a file unless you `export` it. **Python has no
`export` keyword.** Every name defined at the top level of a module
(functions, classes, variables, even the modules *it* imported) can be
imported by anyone. Python is "public by default".

So how does a Python programmer say "this part is private"? Three tools, all
used in `downloader.py`:

**1. A leading underscore, by convention.** `_choose_format`,
`_base_options`, `_javascript_runtimes`, `_has_combined_format` and
`_SilentLogger` all start with `_`. It means: *internal, used inside this file
only; if you use it from outside and it changes, that is your problem.*
Python does not stop you. `downloader._choose_format(False, 720, True)` works
perfectly well from another file. It is a gentleman's agreement, and every
Python programmer respects it.

**2. `__all__`, the closest thing Python has to an export list:**

```python
__all__ = [
    "DEFAULT_OUTPUT_DIR",
    "QUALITY_CHOICES",
    "DownloadError",
    "ffmpeg_available",
    "javascript_runtime_available",
    "fetch_info",
    "download",
]
```

This does two things. It controls exactly what `from downloader import *`
copies (only these seven names). It also documents, for humans and for code
editors, "this is the public interface of this module". It does not block
`import downloader` followed by `downloader._choose_format`.

**3. Accidental "re-exports", and why `__all__` matters.** `downloader.py`
contains `from pathlib import Path`. That means `from downloader import Path`
*also works*, because `Path` is now a top-level name in `downloader`. Nobody
should write that, but Python allows it. `__all__` tells readers which names
are meant to be used.

**Try it.** `dir(module)` lists every name inside a module:

```powershell
python -c "import downloader; print([n for n in dir(downloader) if not n.startswith('__')])"
```

You will see the seven public names, the five `_private` ones, *and*
`Path`, `shutil` and `yt_dlp`, the modules `downloader.py` itself imported.
Now compare `from downloader import *`, which brings in only the seven names
from `__all__`.

| | JavaScript | Python |
|---|---|---|
| Make something importable | `export` | Nothing to do: it already is |
| Keep something private | Don't export it | Start the name with `_` (convention only) |
| Declare the public list | The set of `export`s | `__all__ = [...]` |
| Import specific names | `import { a } from "./m.js"` | `from m import a` |
| Import everything | `import * as m from "./m.js"` | `import m` (then `m.a`) |
| Default export | `export default` | No equivalent |

### 5.6 `if __name__ == "__main__":`

The last lines of `main.py` are:

```python
if __name__ == "__main__":
    ...
    sys.exit(main())
```

Every module gets a built-in variable called `__name__`:

- When you **run** a file (`python main.py`), Python sets its `__name__` to
  the special text `"__main__"`.
- When a file is **imported**, its `__name__` is its module name
  (`"downloader"`, `"helpers"`, `"main"`).

So this `if` means: **start the program only if this file was run directly,
not if it was imported.** Without it, merely importing `main.py` (from a test
file, say) would start asking questions. Try it: `python -c "import main"`
does nothing visible, because `__name__` is `"main"`.

Names with double underscores on both sides (`__name__`, `__all__`,
`__file__`, `__init__`) are called **dunder** names ("double underscore").
They are reserved for things Python itself gives special meaning to.

### 5.7 Other words you will meet in this code

**Variables and constants.** A variable is a name pointing to a value:
`answer = input(...)`. A *constant* is a variable you promise never to change,
written in `CAPITALS` by convention (`DEFAULT_OUTPUT_DIR`, `QUALITY_CHOICES`,
`DISCLAIMER`). Python does not enforce it; the capitals are a message to
other programmers.

**Function, parameter, argument, return.**

```python
def format_bytes(size: float | None) -> str:    # size is a PARAMETER
    ...
    return f"{size:.1f} {unit}"                  # RETURN hands a value back

format_bytes(4404019)                            # 4404019 is an ARGUMENT
```

A *parameter* is the name in the definition; an *argument* is the actual
value passed in. `return` ends the function and hands back a value. A
function with no `return` hands back `None`.

**Default values and keyword arguments.** In
`def download(info, output_dir=DEFAULT_OUTPUT_DIR, audio_only=False, ...)`,
the `= ...` parts are defaults used when the caller leaves that argument out.
Callers can pass arguments by position (`download(info, folder)`) or by name
(`download(info, audio_only=True)`). Named ones are called *keyword
arguments*.

**`None`.** Python's word for "no value". It is not zero and not an empty
string. `status.get("speed")` returns `None` when yt-dlp does not know the
speed yet.

**Type hints.** In `def fetch_info(url: str, verbose: bool = False) -> dict:`,
`: str` says "url should be text" and `-> dict` says "this returns a
dictionary". `float | None` means "a decimal number, or None". **Python
ignores type hints when running.** They are for humans and for editors like
VS Code, which use them to warn you about mistakes before you run anything.

**Docstring versus comment.** A *docstring* is a string written as the first
thing inside a module, function or class (in triple quotes `"""..."""`). It
becomes the official documentation: type `help(downloader.fetch_info)` in a
Python shell and you will see it. A *comment* starts with `#` and is ignored
by Python entirely. It is for explaining *why* a line exists.

**The main data types used here:**

| Type | Looks like | Used for |
|---|---|---|
| `str` (string) | `"downloads"` | text: links, titles, messages |
| `int` (integer) | `720` | whole numbers: quality, exit codes |
| `float` | `0.5` | decimals: download fraction, speeds |
| `bool` (boolean) | `True`, `False` | yes/no settings: `audio_only`, `verbose` |
| `list` | `[144, 240, 360]` | ordered collections: `QUALITY_CHOICES` |
| `tuple` | `("deno", "node")` | ordered, unchangeable collections |
| `dict` (dictionary) | `{"quiet": True}` | key → value pairs: yt-dlp options, the info about a video |
| `set` | `{144, 240}` | collections with no duplicates: the list of heights in `show_summary` |

**f-strings and format specifications.** An f-string starts with `f` and
evaluates anything in `{}`: `f"{h}p"` with `h = 720` gives `"720p"`. After a
colon you can add a *format specification*:

| Code in this project | Means | Example result |
|---|---|---|
| `{size:.1f}` | 1 digit after the decimal point | `4.2` |
| `{minutes:02d}` | whole number, at least 2 digits, pad with 0 | `05` |
| `{done / total:6.1%}` | as a percentage, 1 decimal, 6 characters wide | ` 42.0%` |
| `{len(html):,}` | thousands separators | `1,262,568` |
| `{fmt.get('itag'):>3}` | right-align in 3 characters | ` 18` |
| `{label:<9}` | left-align in 9 characters | `720p     ` |
| `{body[:200]!r}` | show the `repr()`: quotes and escape codes visible | `'<html>\n...'` |

**Comprehensions and generator expressions.** A compact way to build a
collection from another. In `show_summary`:

```python
heights = sorted({f["height"] for f in info.get("formats", [])
                  if f.get("height") and f.get("vcodec") != "none"})
```

Read it as: *for each format `f`, if it has a height and has a picture, take
its height; put all of those in a set* (the curly braces make a set, which
removes duplicates), *then sort them.* In `_has_combined_format`, the same
shape without brackets inside `any(...)` is a *generator expression*: it
produces values one at a time, and `any` stops at the first `True`.

**Class, object, method, `self`.** A *class* is a blueprint; an *object*
(also called an *instance*) is one thing built from it. `_SilentLogger` is a
class; `_SilentLogger()` (with brackets) makes an object. Functions defined
inside a class are *methods*; their first parameter, `self`, is the object
the method was called on. `pass` means "do nothing": a placeholder where
Python requires at least one statement.

**Duck typing.** yt-dlp does not care what *class* its logger is. It only
calls `.debug()`, `.warning()` and so on. "If it walks like a duck and quacks
like a duck, it is a duck." Our `_SilentLogger` has those four methods, so it
works, even though it has nothing to do with yt-dlp.

**Inheritance.** `class DownloadError(Exception):` means "a `DownloadError`
is a kind of `Exception`". It inherits everything an exception can do, so it
can be raised and caught. Its body is only a docstring, and that is enough.

**Exceptions: `try`, `except`, `raise`.** An *exception* is Python's way of
signalling that something went wrong. It travels up through the functions
that called each other until something *catches* it:

```python
try:
    info = downloader.fetch_info(args.url, args.verbose)   # might fail
except downloader.DownloadError as error:                  # if it does...
    print(f"Could not read that video:\n  {explain(error)}")
    return 1
```

`raise` starts an exception yourself. In `downloader.py`,
`raise DownloadError(error) from error` catches yt-dlp's error and raises
*ours* instead. `from error` chains them, so when a programmer is debugging,
the original error and its details are still attached. Always catch
**specific** exceptions. A bare `except:` would also swallow Ctrl+C and real
bugs.

**`KeyboardInterrupt`.** The exception Python raises when you press
**Ctrl+C**. `main.py` catches it to say goodbye politely instead of printing
a long traceback.

**`with` and context managers.**

```python
with yt_dlp.YoutubeDL(options) as ydl:
    info = ydl.extract_info(...)
```

`with` guarantees clean-up. When the indented block ends, *even if an error
happens inside it*, the `YoutubeDL` object is closed properly (network
connections released and so on). Objects that support `with` are called
*context managers*. You have probably met the same idea as
`with open("file.txt") as f:`.

**Callback / hook.** A function you hand to someone else, for *them* to call
later. We pass `show_progress` to yt-dlp, and yt-dlp calls it many times per
second during a download. Note that there are **no brackets**:

```python
downloader.download(info, ..., show_progress, ...)   # hand over the function
downloader.download(info, ..., show_progress(), ...) # WRONG: calls it now, passes its result
```

In Python, functions are values like any other. You can store them in
variables, put them in lists (`"progress_hooks": [progress_hook]`), and pass
them around.

**`argparse.Namespace`.** The object `parse_args()` gives back: a simple
container with one attribute per option, such as `args.url`, `args.audio` and
`args.quality`.

**Command line, CLI, argument, option, flag.** A *command-line interface*
(CLI) is a program you control by typing. In
`python main.py LINK --quality 360 --audio`:
`LINK` is a *positional argument* (identified by its position), `--quality 360`
is an *option* that takes a value, and `--audio` is a *flag*, an option that
is simply on or off. `-q` is the short form of `--quality`.

**Standard output, standard error, `\r`, flushing.** `print` writes to
*standard output* (stdout); error messages conventionally go to *standard
error* (stderr). `\r` is the *carriage return* character: it moves the cursor
back to the start of the line without starting a new one, which is how the
progress bar redraws itself in place. `flush=True` tells Python to show the
text now rather than waiting to collect more.

**Exit code.** Every program returns a number to the operating system when it
ends. **0 means success**; anything else means a problem. `sys.exit(main())`
passes on whatever `main()` returned. We use 1 for "failed" and 130 for
"stopped with Ctrl+C" (a Unix convention: 128 + 2, and 2 is the interrupt
signal's number). Scripts and other programs check this number: in PowerShell
it is in `$LASTEXITCODE`.

**PATH.** An *environment variable*: a setting the operating system keeps
for every program. It holds a list of folders. When you type `ffmpeg`, the
system searches those folders for a program called `ffmpeg`. Installing a
tool usually means adding its folder to PATH, which is why you open a new
terminal afterwards.

**API.** *Application Programming Interface*: the set of functions, options
and data a piece of software offers to *other programs*. The names in
`downloader.__all__` are our module's API. `YoutubeDL`, its options and
methods are yt-dlp's API.

**Dependency.** A library your project needs. yt-dlp is our dependency, and
yt-dlp has dependencies of its own (section 6.4).

---

## 6. Every library explained

### 6.1 Standard library modules (come with Python)

#### `argparse`: reading the command line (used in `main.py`)

*Name: "argument parser".* It turns the words typed after `python main.py`
into a tidy object, and writes the `--help` screen for you.

| What we use | What it does |
|---|---|
| `argparse.ArgumentParser(description=..., epilog=...)` | Creates the parser. The description and epilog appear at the top and bottom of `--help`. |
| `.add_argument("url", nargs="?")` | A positional argument. `nargs="?"` makes it optional ("zero or one"), so the program can ask for it instead. |
| `.add_argument("-a", "--audio", action="store_true")` | A flag: `args.audio` is `True` if typed, `False` if not. |
| `.add_argument("-q", "--quality", type=int, default=720, choices=[...])` | Converts the text `"360"` to the number `360`, uses 720 if missing, and rejects anything not in the list with a clear error. |
| `.add_argument("-o", "--output", type=Path, ...)` | Any function can be a `type`: the typed text is passed to `Path(...)`. |
| `.parse_args()` | Reads the real command line and returns a `Namespace`. |

Without argparse you would pick apart the list `sys.argv` yourself, and write
your own error messages and help text.

#### `sys`: talking to the Python system (used in `main.py`)

*Name: "system".* Gives access to the Python interpreter itself.

| What we use | What it does |
|---|---|
| `sys.exit(code)` | Ends the program with an exit code (section 5.7). |
| `sys.path` (in section 5.3) | The list of folders Python searches when importing. |
| `sys.modules` (in section 5.3) | Python's memory of modules already imported. |

#### `pathlib`: file paths as objects (used in `main.py`, `downloader.py`)

*Name: "path library".* Instead of gluing text together (and getting `\`
versus `/` wrong between Windows and macOS), you work with `Path` objects.

| What we use | What it does |
|---|---|
| `Path("downloads")` | Makes a path object. |
| `path / "name.mp4"` | The `/` operator joins paths correctly on every operating system. |
| `Path(__file__)` | `__file__` is a dunder variable holding the location of the current file. |
| `.resolve()` | Turns a relative path into a full, absolute one. |
| `.parent` | The folder containing a path. |
| `str(path)` | Converts back to plain text, for libraries that want text. |

So `Path(__file__).resolve().parent / "downloads"` reads: *the full path of
this file → the folder it lives in → a `downloads` folder inside that.*

#### `shutil`: shell utilities (used in `downloader.py`)

*Name: "shell utilities".* High-level file operations: copy, move, delete
whole folders. We use one function:

| What we use | What it does |
|---|---|
| `shutil.which("ffmpeg")` | Searches PATH for a program, exactly as the terminal would. Returns its location, or `None` if not found. |

That is how the program knows whether ffmpeg, Deno and Node are installed.

#### `json`: JavaScript Object Notation (used in `old_methods/02`)

*Name: JSON is the text format most web services use to exchange data.* It
looks like Python dictionaries and lists.

| What we use | What it does |
|---|---|
| `json.JSONDecoder().raw_decode(text, start)` | Reads *one* complete JSON value starting at position `start`, and ignores whatever follows. Perfect for pulling a JSON object out of the middle of a web page. |

The everyday functions are `json.loads(text)` (text → Python) and
`json.dumps(obj)` (Python → text).

#### `urllib`: fetching web addresses (used in `old_methods/`)

*Name: "URL library".* A package of modules for working with web addresses.

| What we use | What it does |
|---|---|
| `urllib.request.urlopen(url_or_request, timeout=...)` | Downloads a web address. Used with `with`, it closes the connection afterwards. |
| `urllib.request.Request(url, headers={...})` | Lets you add headers, such as a `User-Agent` that says which browser you are pretending to be. |
| `urllib.parse.urlencode({...})` | Turns a dictionary into a query string: `{"video_id": "abc"}` → `video_id=abc`. |
| `urllib.parse.parse_qs(text)` | The reverse: query-string text → dictionary. |
| `urllib.error.HTTPError` | Raised when the server answers with an error status such as 404 or 410. Has `.code` and `.reason`. |
| `urllib.error.URLError` | Raised when you cannot connect at all (no internet, wrong address). |

Professional code usually uses the third-party **requests** library instead,
which is friendlier. The old-method scripts use `urllib` so they run with
nothing installed.

#### Built-in functions (no import needed)

| Function | Used for |
|---|---|
| `print(...)` | Writing to the screen. `end=""` stops the automatic new line; `flush=True` shows the text immediately. |
| `input(prompt)` | Showing a question and reading what the user types, as text. |
| `int(text)` | Converting `"360"` to `360`. |
| `str(x)` | Converting anything to text. |
| `bool(x)` | `True` for non-empty things, `False` for empty ones (`{}`, `""`, `0`, `None`). |
| `len(x)` | Length of a string, list or dictionary. |
| `sorted(x)` | A new, sorted list. |
| `any(...)` | `True` if at least one item is true. |
| `divmod(a, b)` | Division and remainder at once: `divmod(3725, 3600)` → `(1, 125)`. |
| `min`, `max` | Smallest/largest; used to keep a fraction between 0 and 1. |

String methods used: `.strip()` (remove surrounding spaces), `.lower()`,
`.startswith("a")`, `.isdigit()`, `.removeprefix("ERROR: ")`, `.ljust(70)`
(pad with spaces to a width) and `", ".join(list)` (glue a list into one
string).

### 6.2 yt-dlp (`import yt_dlp`): the library doing the heavy lifting

**What it is.** A free, open-source downloader for YouTube and well over a
thousand other sites. It began around the start of 2021 as a fork (an
independent copy) of youtube-dl, the original tool from 2006, by way of an
earlier fork called youtube-dlc (section 9.9). It works two ways:

- as a **command-line program**: `python -m yt_dlp -F LINK` lists every
  format of a video; try it;
- as a **library** you import, which is how our code uses it.

**Why the name has a hyphen on PyPI but an underscore in Python.** The
package you *install* is `yt-dlp`. The module you *import* is `yt_dlp`,
because Python names cannot contain hyphens (`yt-dlp` would be read as
"`yt` minus `dlp`"). This mismatch is common: you install `pycryptodomex`
but import `Cryptodome`, and you install `beautifulsoup4` but import `bs4`.

**The pieces we use:**

| Piece | What it is |
|---|---|
| `yt_dlp.YoutubeDL(options)` | The main class. You create one with a dictionary of options, and use it with `with`. |
| `ydl.extract_info(url, download=False, process=False)` | Contacts the site and returns a dictionary of information. `download=False`: do not download. `process=False`: skip the format-choosing stage, because we do that later. |
| `ydl.process_ie_result(info, download=True)` | Takes an info dictionary we already have, chooses formats, and downloads. ("IE" stands for *information extractor*, yt-dlp's name for the code that understands one website.) Doing it in two steps means the YouTube page is fetched once, not twice: roughly 1.3 MB saved per video. |
| `yt_dlp.utils.YoutubeDLError` | The parent class of all yt-dlp errors (`DownloadError`, `ExtractorError`, and so on). Catching the parent catches all of them. |

**The options dictionary.** Every setting is a key. The ones we use:

| Option | Our value | Meaning |
|---|---|---|
| `"noplaylist"` | `True` | If a link has `&list=...` in it, download the one video, not the whole playlist. |
| `"noprogress"` | `True` | Don't draw yt-dlp's own progress bar; we draw ours. |
| `"quiet"` | `True` (unless `--verbose`) | Don't print routine messages. |
| `"logger"` | `_SilentLogger()` (unless `--verbose`) | Where yt-dlp should send messages. |
| `"js_runtimes"` | e.g. `{"node": {}}` | Which JavaScript engines yt-dlp may use. Each value can hold settings such as `{"path": "..."}`. |
| `"format"` | e.g. `"bestaudio[ext=m4a]/bestaudio/best"` | Which format(s) to download: the format selector, below. |
| `"outtmpl"` | `".../downloads/%(title)s [%(id)s].%(ext)s"` | The *output template*: where to save, and how to name the file. |
| `"progress_hooks"` | `[show_progress]` | A **list** of functions to call with progress updates. |
| `"merge_output_format"` | `"mp4"` | When joining picture and sound, produce an `.mp4`. |
| `"postprocessors"` | `[{"key": "FFmpegExtractAudio", ...}]` | Jobs to run after downloading. This one converts sound to MP3 with ffmpeg. |

**The output template.** `%(title)s` is replaced by the video's title,
`%(id)s` by its 11-character ID, `%(ext)s` by the file extension. The `s`
means "as text", as in Python's old `%` string formatting. yt-dlp also replaces
characters that are not allowed in file names (Windows forbids `\ / : * ? " <
> |`).

**The format selector: a mini-language.**

| Piece | Meaning |
|---|---|
| `best` | the best format containing **both** picture and sound |
| `bestvideo` / `bestaudio` | the best picture-only / sound-only stream |
| `[height<=720]` | filter: picture 720 pixels tall or less |
| `[ext=m4a]` | filter: this file extension |
| `[vcodec^=avc1]` | filter: video codec name **starts with** `avc1` (H.264). `^=` means "starts with"; `$=` means "ends with"; `*=` means "contains". |
| `A+B` | download A and B, then join them (needs ffmpeg) |
| `A/B` | A if available, otherwise B |

So our video selector,
`bestvideo[height<=720][vcodec^=avc1]+bestaudio[ext=m4a]/bestvideo[height<=720]+bestaudio/best[height<=720]/best`,
reads: *best H.264 picture up to 720p plus best AAC sound; if impossible, any
picture up to 720p plus any sound; if impossible, a combined file up to 720p;
if all else fails, the best combined file of any size.*

**The info dictionary.** What `extract_info` returns. It has dozens of keys;
we use these:

| Key | Contents |
|---|---|
| `"title"`, `"uploader"`, `"channel"` | Text |
| `"duration"` | Length in seconds |
| `"license"` | The licence, when the uploader chose one other than YouTube's standard licence |
| `"_type"` | `"video"`, or `"playlist"`/`"url"` for other kinds of link |
| `"formats"` | A list of dictionaries, one per format, each with keys like `"format_id"`, `"ext"`, `"height"`, `"vcodec"`, `"acodec"`, `"filesize"`. `"none"` (as text) means "no picture" or "no sound". |
| `"requested_downloads"` | Added after downloading. Its `"filepath"` is where the finished file ended up. |

**The progress dictionary.** What our hook receives:

| Key | Contents |
|---|---|
| `"status"` | `"downloading"`, `"finished"` or `"error"` |
| `"downloaded_bytes"` | Bytes so far |
| `"total_bytes"` / `"total_bytes_estimate"` | Final size, exact or guessed. Either may be missing. |
| `"speed"` | Bytes per second, or `None` |
| `"eta"` | Estimated seconds remaining |
| `"filename"`, `"info_dict"` | Which file, and the info about it |

Official reference: the "Embedding yt-dlp" section of the yt-dlp README, and
the docstring at the top of the `YoutubeDL` class, which lists every option.

### 6.3 yt-dlp-ejs: the puzzle solver

*Name: "EJS", external JavaScript.* A small companion package, installed by
the `[default]` extra, containing the JavaScript that yt-dlp hands to Deno or
Node to solve YouTube's challenges. It is kept separate so it can be updated
on its own. Without it (and without a runtime), YouTube downloads become
limited or impossible. Section 9.8 explains why it exists.

### 6.4 The helper packages pip installed for you

Run `python -m pip list` and you will see more than you asked for. These are
**dependencies**: yt-dlp needs them, so pip fetched them automatically. See
exactly what a package requires with `python -m pip show yt-dlp`.

| Package | Import name | What it does for yt-dlp |
|---|---|---|
| `brotli` | `brotli` | Decompresses web pages sent with Brotli compression, Google's space-saving format. Less data over the network. |
| `certifi` | `certifi` | An up-to-date list of trusted certificate authorities, used to check that an HTTPS site really is who it claims to be. |
| `mutagen` | `mutagen` | Reads and writes audio file tags (title, artist, cover art). yt-dlp uses it for options such as embedding thumbnails. |
| `pycryptodomex` | `Cryptodome` | Encryption and decryption. Some sites encrypt their video streams (AES); not needed for YouTube. |
| `requests` | `requests` | The most popular Python library for making web requests. yt-dlp can use it as its networking engine. |
| `urllib3` | `urllib3` | The lower-level engine underneath `requests`: connection pools and retries. |
| `charset-normalizer` | `charset_normalizer` | Guesses which text encoding a web page uses (UTF-8, Latin-1...). Needed by `requests`. |
| `idna` | `idna` | Handles internationalised domain names (web addresses in non-Latin scripts). Needed by `requests`. |
| `websockets` | `websockets` | Keeps two-way live connections open. Some live-streaming sites need it. |

### 6.5 Programs that are not Python libraries

| Program | What it is | Why we need it |
|---|---|---|
| **ffmpeg** | A command-line toolkit for recording, converting and combining audio and video. It powers a large share of the world's video software. ("FF" stands for "fast forward"; "mpeg" is the video-standards group.) | Joins separate picture and sound into one file; converts audio to MP3. yt-dlp runs it as a separate program (a *subprocess*). |
| **Deno** | A JavaScript runtime: a program that runs JavaScript outside a browser. Made by Ryan Dahl, who also created Node.js. | Runs yt-dlp-ejs's puzzle-solving code. |
| **Node.js** | The best-known JavaScript runtime, used across web development. | An alternative to Deno (version 22 or newer). |

### 6.6 Libraries from the past (not used here)

**youtube-dl**, **pytube** and **pytubefix** appear in thousands of older
tutorials. Section 9.9 explains what happened to each, and why this project
uses yt-dlp instead.

---

## 7. The code, explained piece by piece

Open each file in your editor alongside this section.

### 7.1 `helpers.py`: three small tools

This module has no imports at all, and knows nothing about YouTube. That is
deliberate: small, general functions are easy to test and to reuse in other
projects.

```python
def format_bytes(size: float | None) -> str:
    if size is None:
        return "unknown size"
    for unit in ("B", "KB", "MB", "GB"):
        if size < 1024:
            return f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} TB"
```

- It first handles the "no value" case, so the rest of the function can
  assume a number. This pattern is called a **guard clause**.
- Then it loops through units. If the number is under 1024, it fits this unit:
  return it. Otherwise divide by 1024 (`/=` means `size = size / 1024`) and
  try the next unit. 4,404,019 bytes → 4300.8 KB → **4.2 MB**.
- Why 1024 and not 1000? Computers count in powers of two (2¹⁰ = 1024).

```python
def format_duration(seconds: float | None) -> str:
    ...
    hours, remainder = divmod(seconds, 3600)
    minutes, secs = divmod(remainder, 60)
    if hours:
        return f"{hours}:{minutes:02d}:{secs:02d}"
    return f"{minutes}:{secs:02d}"
```

`divmod` returns two values at once (a *tuple*), and
`hours, remainder = ...` unpacks them into two variables. 3725 seconds → 1
hour, 125 left → 2 minutes, 5 left → `1:02:05`. `:02d` pads to two digits
so it shows `02`, not `2`.

```python
def progress_bar(fraction: float, width: int = 20) -> str:
    fraction = max(0.0, min(1.0, fraction))
    filled = int(width * fraction)
    return "[" + "#" * filled + "-" * (width - filled) + "]"
```

`max(0.0, min(1.0, x))` *clamps* the value between 0 and 1, in case yt-dlp's
size estimate is off and we download 102% of it. `"#" * 10` repeats a string
ten times.

### 7.2 `downloader.py`: the engine

**The top of the file:**

```python
import shutil
from pathlib import Path

import yt_dlp

__all__ = [...]

DEFAULT_OUTPUT_DIR = Path(__file__).resolve().parent / "downloads"
QUALITY_CHOICES = [144, 240, 360, 480, 720, 1080]
```

Imports grouped per PEP 8, the public list (section 5.5), then two constants.
`DEFAULT_OUTPUT_DIR` uses `__file__` so downloads always land *inside the
project folder*. A plain `Path("downloads")` would be relative to wherever the
terminal happened to be, and files would scatter across your computer.

**Our own error type:**

```python
class DownloadError(Exception):
    """..."""
```

yt-dlp raises several different errors. `downloader.py` catches all of them
and raises this one instead. So `main.py` only needs to know about
`downloader.DownloadError`, and never imports `yt_dlp`. If one day you swap
yt-dlp for another library, only this file changes. This is called
**hiding an implementation detail**, and it is one of the most useful habits
in programming.

**The silent logger:**

```python
class _SilentLogger:
    def debug(self, message):
        pass
    def info(self, message):
        pass
    def warning(self, message):
        pass
    def error(self, message):
        pass
```

yt-dlp is chatty, and some of its warnings look alarming ("please report this
issue") even when it has already recovered by itself. We give it an object
whose methods ignore everything (duck typing, section 5.7). Real errors still
arrive as exceptions. When you need to see what yt-dlp is saying, run
`main.py` with `--verbose`, which skips this logger.

**Finding the helper programs:**

```python
def ffmpeg_available() -> bool:
    return shutil.which("ffmpeg") is not None

def _javascript_runtimes() -> dict:
    runtimes = {}
    for program in ("deno", "node"):
        if shutil.which(program):
            runtimes[program] = {}
    return runtimes
```

`is not None` compares with `None` specifically, which is the correct way to
check it. `_javascript_runtimes` builds a dictionary like
`{"deno": {}, "node": {}}` for whichever are installed. yt-dlp only looks for
Deno by default, so without this, a machine with only Node.js would fail.
`javascript_runtime_available()` wraps it in `bool(...)`: an empty dictionary
is `False`, and a non-empty one is `True`.

**Shared settings:**

```python
def _base_options(verbose: bool) -> dict:
    options = {
        "noplaylist": True,
        "noprogress": True,
    }
    if not verbose:
        options["quiet"] = True
        options["logger"] = _SilentLogger()
    runtimes = _javascript_runtimes()
    if runtimes:
        options["js_runtimes"] = runtimes
    return options
```

Both public functions need the same basic settings, so they are built in one
place. This is the **DRY** principle: *Don't Repeat Yourself*. Note the
`if runtimes:` check: if we passed an *empty* dictionary, yt-dlp would take
it to mean "use no JavaScript engine at all", which is worse than leaving the
option out.

**Step one: fetch the information.**

```python
def fetch_info(url: str, verbose: bool = False) -> dict:
    try:
        with yt_dlp.YoutubeDL(_base_options(verbose)) as ydl:
            info = ydl.extract_info(url, download=False, process=False)
    except yt_dlp.utils.YoutubeDLError as error:
        raise DownloadError(error) from error

    if info.get("_type", "video") != "video":
        raise DownloadError("That link is a playlist or channel. Paste a link to one video.")
    return info
```

- `try` / `except` / `raise ... from` translates yt-dlp's errors into ours.
- `info.get("_type", "video")` reads a key, returning `"video"` if the key is
  missing. `dict.get` never crashes on a missing key, while `info["_type"]`
  would raise a `KeyError`.
- A playlist link gives back a playlist rather than a video. We refuse it
  with a clear message instead of failing somewhere confusing later.

**Choosing formats:**

```python
def _choose_format(audio_only: bool, max_height: int, can_merge: bool) -> str:
    if audio_only:
        return "bestaudio[ext=m4a]/bestaudio/best"
    if can_merge:
        return (
            f"bestvideo[height<={max_height}][vcodec^=avc1]+bestaudio[ext=m4a]"
            f"/bestvideo[height<={max_height}]+bestaudio"
            f"/best[height<={max_height}]"
            f"/best"
        )
    return f"best[height<={max_height}]/best"
```

Section 6.2 explains the mini-language. Two Python details:

- **Early return.** Each `if` returns straight away, so there is no need for
  `else`.
- **Implicit string joining.** Strings written next to each other inside
  brackets are glued together into one long string. It is a neat way to split
  a long line without `+`.

Why prefer `avc1` (H.264) and `m4a` (AAC)? YouTube also offers VP9 and AV1
picture streams, which are more efficient but which older phones, TVs and
Windows Media Player may not play. H.264 plays nearly everywhere.

**Is there a combined file?**

```python
def _has_combined_format(info: dict) -> bool:
    return any(f.get("vcodec") != "none" and f.get("acodec") != "none"
               for f in info.get("formats", []))
```

A format is combined if it does not say "no picture" and does not say "no
sound". In our September 2026 tests, YouTube offered **no** combined formats
at all for the videos we tried. Hence the next check.

**Step two: download.**

```python
def download(info, output_dir=DEFAULT_OUTPUT_DIR, audio_only=False,
             max_height=720, progress_hook=None, verbose=False) -> Path:
    can_merge = ffmpeg_available()
    if not can_merge and not audio_only and not _has_combined_format(info):
        raise DownloadError("YouTube only offers this video as separate ...")
```

**Fail early.** If the download cannot possibly work, say so *before* using
any data, with a message that tells the user how to fix it.

```python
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
```

The settings are built step by step, adding only what applies. `"192"` means
192 kilobits per second, a common MP3 quality. Converting to MP3 is
*re-encoding*: it costs a little quality and some computer time. Without
ffmpeg we skip it and keep the original `.m4a`, which plays on almost every
device anyway.

> **Measured trade-off.** For *Big Buck Bunny*, the original `.m4a` sound is
> 10.3 MB (AAC at about 128 kbps). The MP3 this code produces is **15.2 MB**,
> 48% bigger, and very slightly *worse*, because converting one lossy
> format into another can only lose detail, never add it. We convert because
> "MP3" is the format everyone recognises. On a phone with little storage,
> keeping the `.m4a` is the better choice. Exercise 10 asks you to make that
> a choice for the user.

```python
    try:
        with yt_dlp.YoutubeDL(options) as ydl:
            result = ydl.process_ie_result(info, download=True)
    except yt_dlp.utils.YoutubeDLError as error:
        raise DownloadError(error) from error

    return Path(result["requested_downloads"][0]["filepath"])
```

`process_ie_result` reuses the info from step one: it chooses formats,
downloads, and runs ffmpeg. The return value tells us where the finished file
is, which after an MP3 conversion is a different file from the one first
downloaded.

> **A real bug found while writing this project.** The first version only
> caught `yt_dlp.utils.DownloadError`. But `process_ie_result` raises a
> *different* error class, `ExtractorError`, when no format matches, so the
> program crashed with a traceback. The fix was to catch their shared parent,
> `YoutubeDLError`. Lesson: **catch the parent class when you want every
> error from a library**, and test the failure paths, not just the happy one.

### 7.3 `main.py`: the front door

**Imports and the banner:**

```python
import argparse
import sys
from pathlib import Path

import downloader
from helpers import format_bytes, format_duration, progress_bar

DISCLAIMER = """
...
"""
```

Triple-quoted strings can span many lines, which is ideal for a banner.

**`parse_arguments()`** builds the argparse parser (section 6.1). Notice
`choices=downloader.QUALITY_CHOICES`: the list of allowed values lives in
**one** place, the engine, and the front door reuses it. Change it there and
`--help`, the validation and the interactive question all update together.

**`ask_questions(args)`** runs when no link was typed:

```python
args.url = input("Paste a YouTube link: ").strip()
choice = input("Video or audio only? [v/a] (default v): ").strip().lower()
args.audio = choice.startswith("a")
```

- `input()` always returns **text**. `.strip()` removes stray spaces and
  new lines around it (very common when pasting).
- `.lower()` means "A" and "a" are treated the same.
- `choice.startswith("a")` is `True` for "a", "audio" or "Audio".
- It changes the `args` object directly, so after this function the rest of
  `main()` does not care whether answers came from the command line or from
  questions.

```python
if answer.isdigit() and int(answer) in downloader.QUALITY_CHOICES:
    args.quality = int(answer)
```

**Validate input before converting it.** `int("abc")` would crash;
`.isdigit()` checks first. `and` *short-circuits*: if the left side is
`False`, Python never runs the right side, so `int()` only runs on digits.

**`show_summary(info)`** prints the key facts, using `info.get(...)` for
safety, and `or` to supply fallbacks: `info.get('uploader') or
info.get('channel')` means "the uploader, or if that is empty, the channel".
The heights line is the set comprehension from section 5.7. It skips formats
whose `vcodec` is `"none"`, which removes sound-only streams *and* YouTube's
storyboards (the tiny preview images you see when hovering over the progress
bar, which show up as fake "27p" and "45p" formats).

**`show_progress(status)`**, the hook:

```python
if status["status"] == "downloading":
    done = status.get("downloaded_bytes") or 0
    total = status.get("total_bytes") or status.get("total_bytes_estimate")
    line = f"  {format_bytes(done)}"
    if total:
        line = f"  {progress_bar(done / total)} {done / total:6.1%} of {format_bytes(total)}"
    if status.get("speed"):
        line += f"  {format_bytes(status['speed'])}/s"
    print("\r" + line.ljust(70), end="", flush=True)
elif status["status"] == "finished":
    print(f"\r  {progress_bar(1)} 100.0%  part done".ljust(71))
```

- It starts with a simple line and upgrades it if the total size is known.
  **Never divide without checking the divisor**: `done / total` with no
  total would crash.
- `"\r"` + `end=""` redraws the same line. `.ljust(70)` pads with spaces so a
  shorter new line fully covers a longer old one.
- A video download shows **two** bars: one for the picture stream, one for
  the sound stream. Each says "part done", and then ffmpeg joins them.

**`explain(error)`** removes yt-dlp's `ERROR: ` prefix. It is a tiny
function, but giving it a name makes `main()` read like English.

**`main()`** is the story of the program, top to bottom:

1. read arguments, print the disclaimer;
2. warn if no JavaScript engine is installed;
3. ask questions if no link was given;
4. fetch info, or explain the failure and **return 1**;
5. show the summary, and stop there if `--info`;
6. warn if ffmpeg is missing;
7. **ask for confirmation of the right to download**. Anything except `y` or
   `yes` cancels. The safe answer is the default, which is why the prompt
   shows `[y/N]` with a capital N;
8. download, or explain the failure and **return 1**;
9. print where the file was saved and **return 0**.

Each step that can fail handles its own failure and leaves early. This keeps
the code flat, with no deep nesting of `if` inside `if` inside `try`.

**The entry point:**

```python
if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\n\nStopped (Ctrl+C). Any leftover .part file can be deleted.")
        sys.exit(130)
```

Run directly → call `main()` → exit with its return value. Ctrl+C anywhere →
a polite message and exit code 130.

### 7.4 The `old_methods/` scripts

These use only the standard library and are covered with section 9: script
01 in section 9.2, script 02 in section 9.3. Read each one's docstring first;
each explains the era it comes from. They are **historical demonstrations
that fail on purpose**.

---

## 8. Running the program

Activate your virtual environment first (section 3.3), then, from the project
folder:

| Command | What happens |
|---|---|
| `python main.py` | Interactive: asks for the link, video or audio, and quality. |
| `python main.py LINK` | Best video up to 720p. |
| `python main.py LINK --quality 480` | Best video up to 480p: a much smaller file. |
| `python main.py LINK --audio` | Sound only: `.mp3` with ffmpeg, `.m4a` without. |
| `python main.py LINK --info` | Details only. Uses 1 to 2 MB of data and downloads nothing. |
| `python main.py LINK -o C:\Users\you\Videos` | Save somewhere else. |
| `python main.py LINK --verbose` | Also show yt-dlp's own messages, for debugging. |
| `python main.py --help` | List every option. |

**Always put the link in quotes.** YouTube links often contain `&`, which
PowerShell and other shells treat as a special character.

A real audio download of the Creative Commons film:

```text
> python main.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --audio

  (disclaimer banner and summary, as in section 2.1)

  Note: ffmpeg is not installed. Most YouTube videos now need it,
  because picture and sound arrive separately and must be joined.
  Audio-only still works, saved as .m4a instead of .mp3.

Do you have the right to keep a copy of this video? [y/N]: y

  [####################] 100.0% of 9.8 MB  56.6 KB/s
  [####################] 100.0%  part done

Saved to: C:\...\youtube_downloader\downloads\Big Buck Bunny 60fps 4K - Official Blender Foundation Short Film [aqz-KE-bpKQ].m4a
```

And a real video download at 144p, with ffmpeg installed. Notice the **two**
progress bars: first the picture stream (4.1 MB), then the sound stream
(9.8 MB). ffmpeg then joins them into a single `.mp4`, and the two separate
files are deleted automatically:

```text
> python main.py "https://www.youtube.com/watch?v=aqz-KE-bpKQ" --quality 144

  (disclaimer banner and summary)

Do you have the right to keep a copy of this video? [y/N]: y

  [####################] 100.0% of 4.1 MB  944.9 KB/s
  [####################] 100.0%  part done
  [####################] 100.0% of 9.8 MB  568.4 KB/s
  [####################] 100.0%  part done

Saved to: C:\...\youtube_downloader\downloads\Big Buck Bunny 60fps 4K - Official Blender Foundation Short Film [aqz-KE-bpKQ].mp4
```

You can check what is inside a file with **ffprobe**, which comes with
ffmpeg:

```powershell
ffprobe -v error -show_entries stream=codec_type,codec_name,width,height -of compact "downloads\Big Buck Bunny 60fps 4K - Official Blender Foundation Short Film [aqz-KE-bpKQ].mp4"
```

It reports one `h264` video stream at 256×144 and one `aac` audio stream:
exactly what our format selector asked for.

While each download runs, its bar redraws itself in place; above is how it
looks at the end. Section 3.1 says
this file is 10.3 MB, yet the program says 9.8 MB. Neither is wrong: see the
note under the table in section 3.1.

**Try the old methods too**, and watch them fail (no venv needed):

```powershell
python old_methods\01_get_video_info.py
python old_methods\02_scrape_watch_page.py
```

**Look under the bonnet** with yt-dlp's own command line:

```powershell
python -m yt_dlp -F "https://www.youtube.com/watch?v=aqz-KE-bpKQ"
```

This prints every format with its ID, extension, resolution, codec and size.
Try to explain each column using section 12.

---

## 9. How the methods have changed, and why the old ones stopped working

Downloading from YouTube has been a twenty-year contest. YouTube changes how
video is delivered; downloader authors adapt; YouTube changes again. Each era
below describes **how it worked**, **what changed**, and **why it no longer
works**. The code sketches are simplified, historical, and **will not run**,
apart from the two scripts in `old_methods/`, which run and demonstrate the
failure live.

### 9.1 Era 1: Flash and the hidden video file (about 2005 to 2010)

**How it worked.** YouTube played videos with Adobe Flash. The watch page
contained, in plain text, the video ID and a short-lived token called `t`.
Put them together and you had the address of an `.flv` (Flash Video) file:

```python
# HISTORICAL SKETCH - the address no longer exists
html = urlopen(f"http://www.youtube.com/watch?v={video_id}").read().decode()
token = re.search(r'"t": "([^"]+)"', html).group(1)
video = urlopen(f"http://www.youtube.com/get_video?video_id={video_id}&t={token}")
```

youtube-dl was born in 2006 doing roughly this.

**What changed.** Browsers moved to HTML5's built-in `<video>` element, and
YouTube made HTML5 its default player in January 2015. Adobe ended Flash
completely at the end of 2020. The `get_video` address and the `t` token
disappeared along the way.

**Why it no longer works.** Neither the file type, the player nor the address
exists any more.

### 9.2 Era 2: the `get_video_info` endpoint (about 2010 to mid-2021)

**How it worked.** YouTube had an undocumented address that answered one
question: *tell me everything about video X*.

```python
# HISTORICAL SKETCH
reply = urlopen(f"https://www.youtube.com/get_video_info?video_id={video_id}").read().decode()
data = parse_qs(reply)
for entry in data["url_encoded_fmt_stream_map"][0].split(","):
    stream = parse_qs(entry)                       # one format per entry
    print(stream["itag"][0], stream["url"][0])     # a direct download link
```

The reply was one long URL-encoded string. Inside it was
`url_encoded_fmt_stream_map`: a comma-separated list of formats, each one
URL-encoded again, each with a direct download link.
Early pytube, youtube-dl and countless blog tutorials used it.

**What changed.** In July and August 2021 the endpoint began answering
**HTTP 410 Gone**. The status code means "this existed, and it has been
permanently removed". Bug reports poured into both projects' issue trackers
at the same time.

**Why it no longer works.** The address is switched off. See for yourself:

```text
> python old_methods\01_get_video_info.py
Asking the old endpoint:
  https://www.youtube.com/get_video_info?video_id=BaW_jenozKc

HTTP 410 Gone
```

**Lesson:** an *undocumented* endpoint is not a promise. Nobody owed its
users a warning.

### 9.3 Era 3: scraping the watch page, and the signature cipher (about 2013 to 2025)

**How it worked.** Tools downloaded the ordinary watch page and dug out a
large JSON object called `ytInitialPlayerResponse`. Under `streamingData`
were two lists: `formats` (combined picture and sound) and `adaptiveFormats`
(separate streams). Each format had either:

- a plain **`url`**: download it straight away; or
- a **`signatureCipher`**: a scrambled signature that had to be unscrambled
  before the link would work.

The unscrambling recipe was hidden inside YouTube's player JavaScript file,
`base.js`. It was a short chain of simple operations, something like:

```python
# HISTORICAL SKETCH of a typical cipher recipe
def decipher(signature: str) -> str:
    chars = list(signature)
    chars.reverse()                                   # reverse everything
    chars = chars[2:]                                 # drop the first two
    chars[0], chars[39] = chars[39], chars[0]         # swap two positions
    return "".join(chars)
```

The catch: **the steps, their order and their numbers changed with every new
player version.** So tools could not hard-code the recipe. They downloaded
`base.js` and used **regular expressions** to find the recipe functions
inside it. Whenever YouTube renamed or reshuffled its JavaScript, the regex
found nothing, and the tool broke. pytube users will remember errors such
as `RegexMatchError: get_throttling_function_name: could not find match for
multiple`: pytube's regex failing to find a function in `base.js` (in that
case, the "n" function of section 9.4). This changing recipe is the "rolling
cipher" the RIAA mentioned in its 2020 notice against youtube-dl.

**What changed.** From 2025 YouTube began delivering video through **SABR**
(section 9.7). The format list is still there, but the links are not.

**Why it no longer works.** Run the script:

```text
> python old_methods\02_scrape_watch_page.py
Downloading the watch page for aqz-KE-bpKQ...
Got 1,262,568 characters of HTML.

Combined formats (picture + sound): 0
Separate formats (picture or sound): 40

  itag 315  2160p60   NO LINK AT ALL
  itag 401  2160p60   NO LINK AT ALL
  ...
  itag 136  720p      NO LINK AT ALL
  ...

Every format is described, but none comes with a link.
Instead there is one 'serverAbrStreamingUrl'. This is SABR: the
player must hold a running conversation with YouTube's server,
which decides what to send next. A simple scraper cannot do that.
```

Forty formats, each described in detail, and not one link, scrambled or
otherwise. (Notice too that the page is 1.26 million characters: well over a
megabyte of data just to *look* at one video.)

**Lesson:** *scraping someone else's HTML with regular expressions is
fragile.* You depend on details the owner never promised to keep.

### 9.4 Era 4: the "n" throttling puzzle (summer 2021 onwards)

**How it worked.** In mid-2021 YouTube's links gained a parameter,
`&n=...`. A real YouTube player transforms that value using yet another
function hidden in `base.js`. If the value is *not* transformed, YouTube
does not refuse the download; it slows it to about **50 KB/s**, so a
10-minute video takes an age.

**What changed.** The transformation was not a simple chain of steps like
the signature cipher. It was real code with loops, arrays and tricks. To run
it, yt-dlp wrote a **small JavaScript interpreter in Python**, and youtube-dl
borrowed it. That kept things working for four more years.

**Why it matters now.** YouTube kept making the puzzle harder, until the home-
made interpreter could not keep up (section 9.8).

**Lesson:** sometimes the other side does not block you; it just makes you
slow enough to give up.

### 9.5 Era 5: combined files disappear (2024 onwards)

**How it worked.** For years YouTube offered at least two ready-made
combined files: **itag 22** (720p MP4 with sound) and **itag 18** (360p MP4
with sound). ("itag" is YouTube's internal number for a format.) Simple tools
downloaded one of those and needed no ffmpeg. pytube's much-loved
`streams.get_highest_resolution()` returned exactly these, which is why it
never gave you more than 720p.

**What changed.** Around mid-2024 YouTube removed itag 22, even from videos
that already had it. When this guide was tested in September 2026, itag 18
was not offered either for any video tried. Every format was picture-only or
sound-only.

**Why it no longer works.** There is no single file to take. You must
download two streams and join them, which is why **ffmpeg is now required**
and why `downloader.py` checks for it before starting.

### 9.6 Era 6: PO tokens and "confirm you're not a bot" (2024 onwards)

**How it works now.** YouTube's apps prove they are genuine by attaching a
**Proof of Origin (PO) token** to their requests. The token comes from
attestation software built into each app: *BotGuard* on the web,
*DroidGuard* on Android, *iOSGuard* on iPhones. Most tokens are tied to one
video, so a fresh token is needed for each. Requests without one can get
**HTTP 403 Forbidden**, or the account or IP address can be blocked.

Separately, YouTube shows **"Sign in to confirm you're not a bot"** to
traffic it finds suspicious, especially from data-centre IP addresses such as
servers and cloud hosts. That is one more reason this project must never be
put on a server: it would be blocked there anyway.

**How yt-dlp copes.** It poses as whichever YouTube *client* currently needs
no token for the job. The choice keeps changing: during testing in September
2026 it used a client called `visionos` (named after the operating system of
Apple's Vision Pro headset). Run with `--verbose` to see which one it uses
today. For harder cases the yt-dlp wiki documents plug-ins that generate
tokens.

**Lesson:** a download is no longer just "fetch a URL". The server wants
proof of *who is asking*.

### 9.7 Era 7: SABR streaming (2025 onwards)

**How it works now.** **SABR** (Server-side Adaptive Bit Rate) replaces the
list of downloadable links with a single streaming address. The player holds
a running conversation with YouTube's server, reporting its buffer and
network conditions, and **the server** decides which pieces of video to send
next. Earlier methods (and our `02_scrape_watch_page.py` demo) expected a
list of links. SABR does not hand one out.

**Why simple tools fail.** You cannot "just download the file"; you would
have to reimplement the player's side of the conversation. yt-dlp avoids SABR
where it can, by choosing clients that still receive ordinary formats, and
there has been experimental work on supporting SABR directly.

### 9.8 Era 8: yt-dlp needs a real JavaScript engine (November 2025)

**What changed.** On 23 September 2025 the yt-dlp team announced that it
would soon need an external JavaScript runtime. They explained that until
then it had relied on "a complicated set of regex patterns to identify the
necessary functions in the YouTube player JS", and on "even more regex to try
and interpret that JavaScript code natively within Python". YouTube had
"spread out" those functions "all over the player", making them far harder to
find, and keeping up after an update could take the maintainers weeks.

From **version 2025.11.12** (12 November 2025), yt-dlp hands the player code
to a real JavaScript engine (**Deno**, **Node.js** or QuickJS) using the
solver scripts in **yt-dlp-ejs**. Without one, YouTube support is officially
"deprecated": fewer formats now, and eventually none.

**Why this is why our setup has so many parts.** Python (our code) → yt-dlp
(the library) → yt-dlp-ejs (the solver) → Deno/Node (to run it) → ffmpeg (to
join the streams). Each part exists because of one of the eras above.

### 9.9 The tools themselves: what happened to them

**youtube-dl (2006 to about 2021 as the main tool).** Created by Ricardo
Garcia in August 2006, and grew to support over a thousand sites. It survived
the 2020 GitHub takedown (section 1.3), but development slowed. It still
exists, but is rarely the tool people reach for today.

**yt-dlp (2021 to now).** Volunteers first forked youtube-dl as
youtube-dlc; by January 2021 the effort had continued as **yt-dlp**. It moved
faster, gained many more features, and is now the standard. Linux
distributions such as Ubuntu package it. It releases often, which is exactly
what a moving target like YouTube demands.

**pytube (until 2023).** The favourite of Python tutorials, because
it was pure Python and delightfully simple:

```python
# HISTORICAL - fails today
from pytube import YouTube
YouTube("https://www.youtube.com/watch?v=aqz-KE-bpKQ").streams.get_highest_resolution().download()
```

It relied on the methods in sections 9.2 to 9.5 and broke with each of them.
Its last release, 15.0.0, came out on **7 May 2023**. When tested for this
guide in September 2026, it failed on the very first request:

```text
urllib.error.HTTPError: HTTP Error 400: Bad Request
```

YouTube no longer accepts the requests pytube sends, and no one is updating
it. **Lesson: before adopting a library, check when it was last released and
whether issues are being answered.**

**pytubefix.** A community fork of pytube that is still being updated. It
fights the same battles as yt-dlp with a much smaller team. We use yt-dlp
because its large team fixes breakages fastest.

**Online converter sites and browser extensions.** "Paste a link, get an MP3"
websites were once everywhere. YouTube-mp3.org, one of the largest, closed in
2017 after being sued by record labels. Google's Chrome Web Store has long
refused extensions that download YouTube videos. Many of the sites still
around make money from aggressive advertising and are a common source of
malware. That is another good reason to understand the tools you run.

### 9.10 The whole story in one table

| Period | Method | What ended it | Test it |
|---|---|---|---|
| 2005 to about 2010 | Scrape the `t` token, fetch the `.flv` via `get_video` | Flash retired; HTML5 player default from 2015 | – |
| about 2010 to mid-2021 | `get_video_info` endpoint | HTTP **410 Gone** (July/August 2021) | `old_methods/01` |
| about 2013 to 2025 | Scrape `ytInitialPlayerResponse`; unscramble `signatureCipher` with regex on `base.js` | Regex broke on each player update; now no links at all | `old_methods/02` |
| summer 2021 onwards | Solve the `n` parameter or be throttled to about 50 KB/s | Puzzle outgrew yt-dlp's Python interpreter | – |
| until mid-2024 | Download combined itag 22 (720p) / 18 (360p) | Removed; separate streams only | `python -m yt_dlp -F LINK` |
| 2024 onwards | Plain requests | PO tokens, bot checks, 403 errors | – |
| 2025 onwards | A list of download links | SABR streaming | `old_methods/02` |
| 2023 | pytube | Unmaintained; HTTP **400** today | – |
| November 2025 onwards | yt-dlp + yt-dlp-ejs + Deno/Node + ffmpeg | *(current method)* | `main.py` |

### 9.11 What this history teaches a programmer

1. **Undocumented endpoints vanish without warning.** Build on official,
   documented APIs whenever one exists.
2. **Scraping HTML with regex is fragile.** It breaks when someone else
   changes something they never promised to keep.
3. **Pick maintained dependencies.** Check release dates and issue activity
   (the pytube lesson).
4. **Keep dependencies updated,** especially ones that deal with a moving
   target (why `requirements.txt` is not pinned here).
5. **Isolate the fragile part.** Only `downloader.py` touches yt-dlp. When
   the next era arrives, there is one file to fix.
6. **Technology and law are tangled together.** The same unscrambling code
   that is "just clever Python" to a student was "circumvention" to a record
   industry lawyer.

---

## 10. When things go wrong

**First, always:** run again with `--verbose` to see yt-dlp's own messages.
**Second:** update yt-dlp with `python -m pip install -U -r requirements.txt`.
**Third:** search the issues on yt-dlp's GitHub page for the exact error text.

| You see | Likely cause | Fix |
|---|---|---|
| `'python' is not recognized...` | Python is not on PATH | Reinstall with "Add python.exe to PATH" ticked, or use `py`. |
| `running scripts is disabled on this system` | PowerShell's execution policy | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, or run `.venv\Scripts\python.exe main.py` directly. |
| `ModuleNotFoundError: No module named 'yt_dlp'` | The venv is not active, or yt-dlp was installed into a different Python | Activate the venv (look for `(.venv)`), then `python -m pip install -r requirements.txt`. |
| Strange errors after creating a file called `yt_dlp.py`, `json.py` and so on | Name shadowing (section 5.3) | Rename your file and delete `__pycache__`. |
| `Warning: neither Deno nor Node.js was found` | No JavaScript runtime | Section 3.6, then open a new terminal. Node must be v22 or newer. |
| `YouTube only offers this video as separate picture and sound streams...` | ffmpeg is missing | Section 3.5, or use `--audio`. |
| `ffmpeg` installed but still "not found" | The terminal was opened before installing | Close it and open a new one. **In VS Code, close the whole program and reopen it**: its built-in terminals copy the PATH VS Code started with, so a new terminal tab is not enough. |
| `Requested format is not available` | The selector matched nothing, often because yt-dlp is outdated | Update yt-dlp; look at `python -m yt_dlp -F LINK`. |
| `HTTP Error 403: Forbidden` | YouTube rejected the stream request (tokens, outdated yt-dlp) | Update yt-dlp. |
| `Sign in to confirm you're not a bot` | Your IP address looks suspicious (VPN, shared or server network) | Turn off the VPN; wait and try later. **Do not** feed the program your Google account's cookies: you risk your account. |
| `This video is unavailable` / `Private video` | Deleted, private, or blocked in your region | Nothing to fix. It is not available to you. |
| `That link is a playlist or channel` | The link is not for one video | Open the video itself and copy its link. |
| Download extremely slow | Poor network, or throttling (section 9.4) | Update yt-dlp; try a lower `--quality`. |
| A `.part` file left in `downloads/` | The download was interrupted | Run the same command again: yt-dlp resumes it. Or delete it. |

---

## 11. Exercises

From easiest to hardest. Try each before looking anything up. yt-dlp's option
names are in the "Embedding yt-dlp" section of its README.

1. **One source of truth.** The number `720` appears in several places in
   `main.py` and `downloader.py`. Create a `DEFAULT_QUALITY` constant in
   `downloader.py`, add it to `__all__`, and use it everywhere.
2. **Show the file size before downloading.** Each format in
   `info["formats"]` has `"filesize"` or `"filesize_approx"`. Estimate the
   total for the chosen quality and print it before the confirmation
   question, using `format_bytes`. This is very useful on mobile data.
3. **Add `--subtitles`.** Hint: the options `"writesubtitles": True` and
   `"subtitleslangs": ["en"]`.
4. **Save the thumbnail.** Hint: `"writethumbnail": True`.
5. **A licence guard.** Refuse to download unless `info.get("license")`
   contains "Creative Commons", *unless* the user passes a new
   `--i-own-this` flag.
6. **Keep a history.** After each successful download, append the title, ID,
   date and licence to a `history.json` file, using the `json` and
   `datetime` modules.
7. **Test the helpers.** Create `test_helpers.py`:

   ```python
   import unittest

   from helpers import format_bytes, format_duration, progress_bar


   class TestHelpers(unittest.TestCase):
       def test_duration_with_hours(self):
           self.assertEqual(format_duration(3725), "1:02:05")

       def test_bytes_unknown(self):
           self.assertEqual(format_bytes(None), "unknown size")


   if __name__ == "__main__":
       unittest.main()
   ```

   Run it with `python -m unittest`. Add tests for `progress_bar(1.5)` and
   `format_bytes(1024)`. (Notice this file also uses the `__main__` trick.)
8. **A window instead of a terminal.** Using `tkinter` (part of the standard
   library), build a small window with a text box and a Download button that
   calls `downloader.fetch_info` and `downloader.download`, **without
   changing `downloader.py` at all**. If you manage it, you have proved why
   the engine never calls `print()` or `input()`.
9. **Read the formats.** Run `python -m yt_dlp -F` on the Creative Commons
   film and explain every column, using section 12.
10. **Let the user keep the original sound.** Section 7.2 shows the MP3 is
    48% bigger than the `.m4a` it came from. Add a `--keep-m4a` flag that
    skips the `FFmpegExtractAudio` post-processor, even when ffmpeg is
    installed. Then measure both files with `ffprobe` and compare.

---

## 12. Video words glossary

| Word | Meaning |
|---|---|
| **Container** | The file type that *holds* video and audio: `.mp4`, `.webm`, `.m4a`, `.mkv`. Like a box; says nothing about how the contents were compressed. |
| **Codec** | How the picture or sound is compressed inside the container ("coder-decoder"). |
| **H.264 / AVC (`avc1`)** | The most widely supported video codec. Plays almost everywhere. |
| **VP9** | Google's video codec. More efficient than H.264; usually in `.webm`. |
| **AV1 (`av01`)** | The newest, most efficient codec. Older devices may not play it. |
| **AAC (`mp4a`, `.m4a`)** | The usual partner of H.264 for sound. |
| **Opus** | An efficient sound codec, usually in `.webm`. |
| **MP3** | The classic sound format. Universally playable, but slightly less efficient. |
| **Resolution / height** | Picture size. "720p" means 720 pixels tall. |
| **fps** | Frames per second. 60 fps looks smoother than 30 but needs far more data. |
| **Bitrate** | Data per second, e.g. 130 kbps (kilobits per second). Higher usually means better quality and bigger files. |
| **itag / format ID** | YouTube's number for one particular combination of container, codec and quality. |
| **Progressive / combined** | Picture and sound in one file. Once common on YouTube; now largely gone. |
| **Adaptive / DASH** | Picture and sound as *separate* streams, which the player combines. DASH = Dynamic Adaptive Streaming over HTTP. |
| **HLS / m3u8** | Apple's streaming method: a playlist file (`.m3u8`) listing many small chunks. |
| **SABR** | Server-side Adaptive Bit Rate: YouTube's newer method, where the server decides what to send (section 9.7). |
| **Merge / mux** | Putting separate picture and sound into one container *without* re-compressing. Fast, and quality is unchanged. |
| **Transcode / re-encode** | Converting from one codec to another (e.g. AAC → MP3). Slower, and loses a little quality. |
| **DRC** | Dynamic Range Compression: sound with the quiet and loud parts evened out. YouTube offers `-drc` versions of some audio streams. |
| **Storyboard** | The tiny preview images shown when you hover over a video's progress bar. They appear as fake formats in yt-dlp's lists. |

---

## 13. Further reading

**Python**
- The Python tutorial on modules and packages: <https://docs.python.org/3/tutorial/modules.html>
- argparse tutorial: <https://docs.python.org/3/howto/argparse.html>
- pathlib: <https://docs.python.org/3/library/pathlib.html>
- venv: <https://docs.python.org/3/library/venv.html>
- PEP 8 on imports: <https://peps.python.org/pep-0008/#imports>
- Errors and exceptions: <https://docs.python.org/3/tutorial/errors.html>

**yt-dlp**
- README, including "Format Selection" and "Embedding yt-dlp": <https://github.com/yt-dlp/yt-dlp#readme>
- Why a JavaScript runtime is needed (EJS): <https://github.com/yt-dlp/yt-dlp/wiki/EJS>
- The announcement: <https://github.com/yt-dlp/yt-dlp/issues/14404>
- PO tokens explained: <https://github.com/yt-dlp/yt-dlp/wiki/PO-Token-Guide>

**Tools**
- ffmpeg: <https://ffmpeg.org>
- Deno: <https://deno.com>
- Node.js: <https://nodejs.org>

**Rules and history**
- YouTube Terms of Service: <https://www.youtube.com/t/terms>
- Nigerian Copyright Commission (Copyright Act 2022): <https://www.copyright.gov.ng>
- youtube-dl's history, including the 2020 takedown: <https://en.wikipedia.org/wiki/Youtube-dl>

---

*End of guide. Keep this project on your own computer, download only what you
have the right to keep, and take the Python skills with you.*
