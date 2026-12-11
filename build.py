"""
build.py — puts the portfolio together.

Run it from the Portfolio folder whenever you change something:

    python build.py              # normal build (also refreshes GitHub repos)
    python build.py --offline    # skip GitHub, reuse the last saved repo list

What it does
------------
1. Reads your settings and content from the data/ folder
   (site.json, internship.json, projects.json).
2. Scans every folder inside images/ (college, internship, experiential, ...)
   and makes a photo gallery for each one. Photos AND short videos work.
   Captions come from the file name:  "03-first-day-at-work.jpg" -> "First day at work".
   You can also write your own captions in images/<folder>/captions.json:
       { "03-first-day-at-work.jpg": "My very first day!" }
3. Finds task screenshots in images/tasks/ — any file whose name starts with a
   task id from internship.json (e.g. sku-analysis.png, sku-analysis-2.png).
4. If you set "github_username" in data/site.json, downloads the list of your
   public GitHub repositories so they appear on the Academic Work page.
5. Writes everything to assets/js/site-data.js, which every page reads.

Only Python's standard library is used — nothing to install.
"""

from __future__ import annotations

import json
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
IMAGES = ROOT / "images"
OUTPUT = ROOT / "assets" / "js" / "site-data.js"
GITHUB_CACHE = DATA / "github_cache.json"

IMAGE_EXT = {".jpg", ".jpeg", ".png", ".gif", ".webp", ".avif", ".svg"}
VIDEO_EXT = {".mp4", ".webm", ".mov"}
# images/ sub-folders that are NOT turned into galleries
NOT_GALLERIES = {"tasks", "projects"}


def load_json(path: Path, default):
    if not path.exists():
        return default
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as err:
        sys.exit(f"\n❌  {path.relative_to(ROOT)} has a typo on line {err.lineno}: {err.msg}\n"
                 "    (Tip: check for a missing comma or quote.)")


def url_path(path: Path) -> str:
    """Web-friendly path relative to the site root (forward slashes)."""
    return path.relative_to(ROOT).as_posix()


def caption_from_name(name: str) -> str:
    stem = Path(name).stem
    stem = re.sub(r"^\d+[\s._-]*", "", stem)          # drop leading numbers used for ordering
    stem = re.sub(r"[_-]+", " ", stem).strip()
    return stem[:1].upper() + stem[1:] if stem else ""


def build_galleries() -> dict:
    galleries = {}
    if not IMAGES.exists():
        return galleries
    for folder in sorted(p for p in IMAGES.iterdir() if p.is_dir()):
        if folder.name in NOT_GALLERIES or folder.name.startswith("_"):
            continue
        captions = load_json(folder / "captions.json", {})
        items = []
        for f in sorted(folder.iterdir(), key=lambda p: p.name.lower()):
            ext = f.suffix.lower()
            if ext not in IMAGE_EXT | VIDEO_EXT:
                continue
            is_video = ext in VIDEO_EXT
            items.append({
                "src": url_path(f),
                "thumb": url_path(f) if is_video else make_thumbnail(f, folder.name),
                "caption": captions.get(f.name, caption_from_name(f.name)),
                "type": "video" if is_video else "image",
            })
        galleries[folder.name] = items
    return galleries


THUMBS = IMAGES / "_thumbs"
THUMB_HEIGHT = 360  # px — small copies so the photo collages load quickly


def make_thumbnail(f: Path, gallery: str) -> str:
    """Make a small copy of a photo in images/_thumbs/ (needs Pillow; falls back to the full photo)."""
    if f.suffix.lower() == ".svg":
        return url_path(f)
    try:
        from PIL import Image, ImageOps
    except ImportError:
        return url_path(f)
    out = THUMBS / gallery / (f.stem + ".jpg")
    if not out.exists() or out.stat().st_mtime < f.stat().st_mtime:
        out.parent.mkdir(parents=True, exist_ok=True)
        with Image.open(f) as im:
            im = ImageOps.exif_transpose(im).convert("RGB")   # keep phone photos the right way up
            if im.height > THUMB_HEIGHT:
                im = im.resize((round(im.width * THUMB_HEIGHT / im.height), THUMB_HEIGHT), Image.LANCZOS)
            im.save(out, quality=80, optimize=True, progressive=True)
    return url_path(out)


def attach_task_screenshots(internship: dict) -> int:
    tasks_dir = IMAGES / "tasks"
    files = sorted(tasks_dir.iterdir(), key=lambda p: p.name.lower()) if tasks_dir.exists() else []
    found = 0
    for cat in internship.get("categories", []):
        for task in cat.get("tasks", []):
            tid = task.get("id", "")
            # 1) files in images/tasks/ named after the task id come first ...
            shots = [url_path(f) for f in files
                     if f.suffix.lower() in IMAGE_EXT
                     and (f.stem == tid or re.match(rf"^{re.escape(tid)}[-_ ]", f.stem))]
            # 2) ... then any photos you listed by hand in internship.json
            for s in task.get("screenshots", []):
                if not (ROOT / s).exists():
                    print(f"   ⚠️  screenshot not found for '{tid}': {s}")
                elif s not in shots:
                    shots.append(s)
            task["screenshots"] = shots
            found += len(task["screenshots"])
    return found


def fetch_github_repos(site: dict, offline: bool) -> list:
    user = (site.get("github_username") or "").strip()
    if not user:
        return []
    cached = load_json(GITHUB_CACHE, {})
    if offline:
        return cached.get("repos", []) if cached.get("user") == user else []

    url = f"https://api.github.com/users/{user}/repos?per_page=100&sort=updated"
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json",
                                               "User-Agent": "portfolio-build-script"})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            raw = json.loads(resp.read().decode("utf-8"))
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as err:
        print(f"   ⚠️  Could not reach GitHub ({err}). Using the last saved list instead.")
        return cached.get("repos", []) if cached.get("user") == user else []

    exclude = {name.lower() for name in site.get("github_exclude_repos", [])}
    repos = []
    for r in raw:
        if r.get("fork") or r.get("private") or r["name"].lower() in exclude:
            continue
        if r["name"].lower() == user.lower():      # skip the special profile README repo
            continue
        repos.append({
            "name": r["name"],
            "url": r["html_url"],
            "description": r.get("description") or "",
            "language": r.get("language") or "",
            "stars": r.get("stargazers_count", 0),
            "homepage": r.get("homepage") or "",
            "updated": datetime.strptime(r["pushed_at"], "%Y-%m-%dT%H:%M:%SZ").strftime("%b %Y")
                       if r.get("pushed_at") else "",
        })
    repos = repos[: int(site.get("github_max_repos", 9))]
    GITHUB_CACHE.write_text(json.dumps({"user": user, "repos": repos}, indent=2), encoding="utf-8")
    return repos


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # emoji-safe on Windows
    offline = "--offline" in sys.argv
    print("📚 Building your portfolio...")

    site = load_json(DATA / "site.json", {})
    internship = load_json(DATA / "internship.json", {})
    projects = load_json(DATA / "projects.json", {}).get("projects", [])

    galleries = build_galleries()
    shots = attach_task_screenshots(internship)
    repos = fetch_github_repos(site, offline)

    bundle = {
        "site": site,
        "internship": internship,
        "projects": projects,
        "github_repos": repos,
        "galleries": galleries,
        "built": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(
        "// AUTO-GENERATED by build.py — do not edit by hand. Edit the files in data/ and images/ instead.\n"
        "window.SITE_DATA = " + json.dumps(bundle, indent=2, ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )

    for name, items in galleries.items():
        print(f"   🖼️  gallery '{name}': {len(items)} item(s)")
    print(f"   📸 task screenshots: {shots}")
    real = [p for p in projects if not p.get("placeholder")]
    print(f"   📚 projects: {len(real)} real, {len(projects) - len(real)} sample")
    print(f"   🐙 GitHub repos: {len(repos)}" + ("" if site.get("github_username") else " (no username set in data/site.json)"))
    print(f"✅ Done! Wrote {url_path(OUTPUT)}")


if __name__ == "__main__":
    main()
