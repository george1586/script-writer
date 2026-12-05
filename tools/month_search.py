"""
YouTube SEARCH Transcript Downloader (this month's uploads)
-----------------------------------------------------------
Searches YouTube for a term with the filter "Upload date: This month" and, for every
video found, saves:
  * the transcript (.txt), the thumbnail (.jpg), the channel, length, views and upload date
  * a spreadsheet "summary.csv" (title, channel, link, upload date, views, views per day)
  * "_ALL_TRANSCRIPTS.txt", every transcript in one file
  * (optional) everything in Notion, on its own sub-page for this search

Run it from the project folder (C:\\Users\\georg\\yt-scripts) in one of two ways:

  For the pipeline (/research runs this for you):
    .venv/Scripts/python tools/month_search.py "how to study effectively" --out videos/2026-12-study/01-data/this-month --max 15

  By hand, answering questions:
    .venv/Scripts/python tools/month_search.py
  It asks for the search term, how many videos, and which video it's for, then saves into that
  video's 01-data/this-month/ folder, where /research and Gemini read it.

Shorts (under 90 seconds) are skipped. Running the same search into the same folder again continues
where it stopped. Notion: by hand it asks once and remembers (tools/notion_settings.txt, which holds
your token: never share or commit it); in pipeline mode it uses Notion only if you add --notion.
"""

import argparse
import csv
import datetime
import json
import pathlib
import re
import sys
import textwrap
import time
import urllib.parse

try:
    import yt_dlp
    import requests
    from youtube_transcript_api import YouTubeTranscriptApi
except ImportError:
    print("\nThe required tools aren't installed yet. From the project folder run:")
    print("   .venv/Scripts/python -m pip install -U yt-dlp youtube-transcript-api requests")
    if len(sys.argv) == 1:
        input("\nPress Enter to close...")
    sys.exit(1)

# ---- Settings you can change ----------------------------------------------
PREFERRED_LANGUAGES = ["en", "ro"]  # tried in this order; otherwise any language
DELAY_SECONDS = 1.5                 # pause between videos so YouTube doesn't block you
DEFAULT_MAX_VIDEOS = 50             # transcripts to save when you just press Enter at "how many"
MAX_AGE_DAYS = 31                   # double-check: skip anything older than this
MIN_SECONDS = 90                    # skip Shorts and clips shorter than this (0 keeps everything)
WRAP = 110                          # transcript line width, so Gemini and Claude can read and cite it
# ---------------------------------------------------------------------------

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
VIDEOS = ROOT / "videos"
SEARCH_ROOT = ROOT / "search results"   # used by hand when there's no video folder to save into
SETTINGS_FILE = HERE / "notion_settings.txt"
# The folders below are set for each search in main()
OUT_DIR = THUMB_DIR = ERROR_LOG = NOTION_DONE_LOG = VIDEOS_FILE = NOTION_PAGE_FILE = None

# YouTube's own search filter: "Upload date: This month" + "Type: Video"
SEARCH_FILTER_THIS_MONTH_VIDEOS = "EgQIBBAB"
YDL_BASE = {"quiet": True, "no_warnings": True, "noprogress": True}


class NoCaptions(Exception):
    pass


# ---------------------------------------------------------------------------
# Method A: youtube-transcript-api
# ---------------------------------------------------------------------------
def method_api(api, video_id):
    try:
        fetched = api.fetch(video_id, languages=PREFERRED_LANGUAGES)
    except Exception as first_error:
        try:
            available = list(api.list(video_id))
        except Exception:
            raise first_error
        if not available:
            raise first_error
        fetched = available[0].fetch()
    text = " ".join(s.text.replace("\n", " ") for s in fetched)
    return re.sub(r"\s+", " ", text).strip()


# ---------------------------------------------------------------------------
# Method B: yt-dlp (backup)
# ---------------------------------------------------------------------------
def _json3_url(formats):
    for f in formats or []:
        if f.get("ext") == "json3" and f.get("url"):
            return f["url"]
    return None


def pick_caption_url(manual, auto):
    manual = {k: v for k, v in (manual or {}).items() if k != "live_chat"}
    auto = auto or {}

    def matches(key, lang):
        return key == lang or key.startswith(lang + "-")

    # 1) human-made captions in a preferred language
    for lang in PREFERRED_LANGUAGES:
        for key in manual:
            if matches(key, lang) and _json3_url(manual[key]):
                return _json3_url(manual[key])
    # 2) auto-generated captions in a preferred language (original, not translated)
    has_orig = any(k.endswith("-orig") for k in auto)
    for lang in PREFERRED_LANGUAGES:
        for key in [f"{lang}-orig"] + ([] if has_orig else [lang]):
            if key in auto and _json3_url(auto[key]):
                return _json3_url(auto[key])
    # 3) any human-made captions
    for key in manual:
        if _json3_url(manual[key]):
            return _json3_url(manual[key])
    # 4) auto-generated captions in the video's own language
    for key in auto:
        if key.endswith("-orig") and _json3_url(auto[key]):
            return _json3_url(auto[key])
    return None


def json3_to_text(data):
    parts = []
    for event in data.get("events", []):
        for seg in event.get("segs", []) or []:
            parts.append(seg.get("utf8", ""))
    return re.sub(r"\s+", " ", " ".join(parts)).strip()


def get_video_info(video_id):
    """Details of one video from yt-dlp (channel, length, views, upload date, captions...).
    process=False skips format selection, which can fail on YouTube without a JavaScript runtime."""
    with yt_dlp.YoutubeDL({**YDL_BASE, "skip_download": True}) as ydl:
        return ydl.extract_info(video_url(video_id), download=False, process=False)


def method_ytdlp(video_id, info=None):
    with yt_dlp.YoutubeDL({**YDL_BASE, "skip_download": True}) as ydl:
        if info is None:
            info = ydl.extract_info(video_url(video_id), download=False, process=False)
        caption_url = pick_caption_url(info.get("subtitles"), info.get("automatic_captions"))
        if not caption_url:
            raise NoCaptions("This video has no captions at all.")
        raw = ydl.urlopen(caption_url).read().decode("utf-8")
    text = json3_to_text(json.loads(raw))
    if not text:
        raise NoCaptions("Captions were empty.")
    return text


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------
def short_reason(err):
    name = type(err).__name__
    msg = str(err).strip()
    if isinstance(err, NoCaptions):
        return msg
    if "yt_dlp" in type(err).__module__ or name == "DownloadError":
        line = msg.splitlines()[0] if msg else name
        line = re.sub(r"^ERROR:\s*(\[[^\]]+\]\s*)?([\w-]{11}:\s*)?", "", line)
        return line[:140]
    return name


def looks_blocked(err):
    text = (type(err).__name__ + " " + str(err)).lower()
    return any(w in text for w in ("blocked", "429", "too many", "not a bot", "sign in to confirm"))


def log_error(video_id, title, errors):
    with ERROR_LOG.open("a", encoding="utf-8") as f:
        f.write(f"=== {title}  [{video_id}]  {time.strftime('%Y-%m-%d %H:%M')}\n")
        for label, err in errors:
            f.write(f"--- {label}: {type(err).__name__}\n{str(err).strip()}\n")
        f.write("\n")


def safe_filename(text):
    text = re.sub(r'[\\/*?:"<>|]', "", text).strip()
    return text[:80] or "untitled"


def video_url(video_id):
    return f"https://www.youtube.com/watch?v={video_id}"


def read_saved_transcript(path):
    """Files are saved as: a few header lines / blank line / transcript (wrapped)."""
    parts = path.read_text(encoding="utf-8").split("\n\n", 1)
    return " ".join(parts[1].split()) if len(parts) == 2 else ""


def format_date(yyyymmdd):
    """'20250312' -> '2025-03-12'"""
    if yyyymmdd and re.fullmatch(r"\d{8}", str(yyyymmdd)):
        d = str(yyyymmdd)
        return f"{d[:4]}-{d[4:6]}-{d[6:]}"
    return None


def hms(seconds):
    if not isinstance(seconds, (int, float)):
        return "unknown"
    seconds = int(seconds)
    h, rest = divmod(seconds, 3600)
    m, s = divmod(rest, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def views_per_day(upload_date, views):
    if not upload_date or not isinstance(views, int):
        return None
    days = (datetime.date.today() - datetime.date.fromisoformat(upload_date)).days
    return views // max(days, 1)


def describe_stats(upload_date, views):
    """One readable line, e.g. 'Uploaded: 2026-11-12 | Views: 1,234,567 (as of 2026-12-03) | ~58,000 views/day'."""
    date_text = upload_date or "unknown"
    views_text = f"{views:,}" if isinstance(views, int) else "unknown"
    line = f"Uploaded: {date_text} | Views: {views_text} (as of {time.strftime('%Y-%m-%d')})"
    per_day = views_per_day(upload_date, views)
    return line + (f" | ~{per_day:,} views/day" if per_day is not None else "")


# ---------------------------------------------------------------------------
# Thumbnails
# ---------------------------------------------------------------------------
def download_thumbnail(video_id, dest):
    """Save the best available thumbnail to dest. Returns its web address, or None."""
    for size in ("maxresdefault", "sddefault", "hqdefault"):
        url = f"https://i.ytimg.com/vi/{video_id}/{size}.jpg"
        try:
            r = requests.get(url, timeout=20)
        except requests.RequestException:
            return None
        # YouTube answers missing sizes with an error or a tiny grey placeholder
        if r.status_code == 200 and len(r.content) > 2000:
            dest.write_bytes(r.content)
            return url
    return None


# ---------------------------------------------------------------------------
# Notion
# ---------------------------------------------------------------------------
class NotionError(Exception):
    def __init__(self, status, message):
        super().__init__(message)
        self.status = status


class Notion:
    API = "https://api.notion.com/v1"
    VERSION = "2022-06-28"

    def __init__(self, token, page_id):
        self.page_id = page_id
        self.session = requests.Session()
        self.session.headers.update({
            "Authorization": f"Bearer {token}",
            "Notion-Version": self.VERSION,
            "Content-Type": "application/json",
        })

    def call(self, method, path, body=None):
        for attempt in range(6):
            try:
                r = self.session.request(method, self.API + path, json=body, timeout=60)
            except requests.RequestException as e:
                if attempt < 5:
                    time.sleep(3)
                    continue
                raise NotionError(0, f"Couldn't reach Notion ({type(e).__name__}). "
                                     "Check your internet connection.")
            if r.status_code == 429 or r.status_code >= 500:  # busy: wait and retry
                time.sleep(float(r.headers.get("Retry-After") or 2 * (attempt + 1)))
                continue
            if r.status_code >= 400:
                try:
                    msg = r.json().get("message", r.text)
                except ValueError:
                    msg = r.text
                raise NotionError(r.status_code, msg)
            return r.json()
        raise NotionError(429, "Notion stayed too busy. Try again later.")

    def check_access(self):
        self.call("GET", f"/pages/{self.page_id}")

    def add_video(self, title, video_id, thumb_url, transcript, stats_line):
        link = video_url(video_id)
        paragraphs = [
            {"object": "block", "type": "paragraph",
             "paragraph": {"rich_text": [{"type": "text", "text": {"content": chunk}}]}}
            for chunk in split_for_notion(transcript)
        ]
        first, rest = paragraphs[:100], paragraphs[100:]  # Notion takes max 100 at a time

        blocks = [{
            "object": "block", "type": "heading_2",
            "heading_2": {"rich_text": [{"type": "text",
                                         "text": {"content": title[:1900], "link": {"url": link}}}]},
        }]
        if thumb_url:
            blocks.append({"object": "block", "type": "image",
                           "image": {"type": "external", "external": {"url": thumb_url}}})
        blocks.append({
            "object": "block", "type": "paragraph",
            "paragraph": {"rich_text": [{"type": "text", "text": {"content": stats_line},
                                         "annotations": {"bold": True}}]},
        })
        blocks.append({
            "object": "block", "type": "paragraph",
            "paragraph": {"rich_text": [{"type": "text",
                                         "text": {"content": link, "link": {"url": link}}}]},
        })
        blocks.append({
            "object": "block", "type": "toggle",
            "toggle": {"rich_text": [{"type": "text", "text": {"content": "Transcript"},
                                      "annotations": {"bold": True}}],
                       "children": first},
        })
        blocks.append({"object": "block", "type": "divider", "divider": {}})

        result = self.call("PATCH", f"/blocks/{self.page_id}/children", {"children": blocks})
        if rest:
            toggle_id = next(b["id"] for b in result["results"] if b["type"] == "toggle")
            for i in range(0, len(rest), 100):
                self.call("PATCH", f"/blocks/{toggle_id}/children", {"children": rest[i:i + 100]})


def split_for_notion(text, limit=1900):
    """Notion allows max 2000 characters per paragraph; split on spaces."""
    text = text.strip()
    if not text:
        return ["(empty transcript)"]
    chunks = []
    while len(text) > limit:
        cut = text.rfind(" ", 0, limit)
        if cut < limit // 2:
            cut = limit
        chunks.append(text[:cut].strip())
        text = text[cut:].strip()
    if text:
        chunks.append(text)
    return chunks


def parse_page_id(link):
    """Get the 32-character page ID from a Notion link (or a bare ID)."""
    link = link.strip().split("?")[0].split("#")[0].rstrip("/")
    last = link.split("/")[-1].replace("-", "")
    if len(last) < 32 or not re.fullmatch(r"[0-9a-fA-F]{32}", last[-32:]):
        return None
    h = last[-32:].lower()
    return f"{h[:8]}-{h[8:12]}-{h[12:16]}-{h[16:20]}-{h[20:]}"


def explain_notion_error(err):
    if err.status == 401:
        return ("Notion didn't accept the API token. Copy it again from your connection's "
                "Configuration tab at app.notion.com/developers/connections")
    if err.status in (403, 404):
        return ("Notion can't see that page. Open the page in Notion, click the "
                "three dots (...) at the top right -> Connections -> + Add connection, "
                "and pick your connection.")
    if err.status == 400:
        return f"Notion rejected the request: {err}"
    return str(err)


def setup_notion(interactive=True):
    """Return a ready Notion object, or None if the user doesn't want Notion.
    Not interactive (pipeline mode): never asks anything, just skips Notion on any problem."""
    if SETTINGS_FILE.exists():
        try:
            s = json.loads(SETTINGS_FILE.read_text(encoding="utf-8"))
        except ValueError:
            s = None
        if s is not None:
            if not s.get("enabled"):
                return None
            notion = Notion(s["token"], s["page_id"])
            try:
                notion.check_access()
                print("\nNotion: connected. Videos will be added to your page.")
                return notion
            except NotionError as e:
                print("\nNotion problem: " + explain_notion_error(e))
                if not interactive or input("Set Notion up again now? (y/n): ").strip().lower() != "y":
                    print("OK, skipping Notion this time (files are still saved).")
                    return None

    if not interactive:
        print("\nNotion isn't set up yet. Run this script once by hand to set it up. Skipping Notion.")
        return None

    if not SETTINGS_FILE.exists():
        print("\n--- One-time Notion setup ---")
        answer = input("Do you also want the videos added to a Notion page? (y/n): ")
        if answer.strip().lower() != "y":
            SETTINGS_FILE.write_text(json.dumps({"enabled": False}), encoding="utf-8")
            print("OK, no Notion. (To change your mind later, delete tools/notion_settings.txt.)")
            return None

    while True:
        token = input("\nPaste your Notion API token:\n> ").strip()
        page_link = input("Paste the link to your Notion page:\n> ").strip()
        page_id = parse_page_id(page_link)
        if not token or not page_id:
            print("That doesn't look right. The page link should look like "
                  "https://www.notion.so/My-Page-1a2b3c...")
        else:
            notion = Notion(token, page_id)
            try:
                notion.check_access()
                SETTINGS_FILE.write_text(json.dumps(
                    {"enabled": True, "token": token, "page_id": page_id}), encoding="utf-8")
                print("Notion connected and saved. You won't be asked again.")
                return notion
            except NotionError as e:
                print("\nNotion problem: " + explain_notion_error(e))
        if input("Try again? (y/n): ").strip().lower() != "y":
            print("OK, skipping Notion this time (files are still saved).")
            return None


def load_done_ids():
    if NOTION_DONE_LOG.exists():
        return set(NOTION_DONE_LOG.read_text(encoding="utf-8").split())
    return set()


def mark_done(video_id):
    with NOTION_DONE_LOG.open("a", encoding="utf-8") as f:
        f.write(video_id + "\n")


# ---------------------------------------------------------------------------
# Search
# ---------------------------------------------------------------------------
def search_videos(term, max_results):
    """Return (video_id, title, views) for YouTube search results from this month."""
    url = "https://www.youtube.com/results?" + urllib.parse.urlencode(
        {"search_query": term, "sp": SEARCH_FILTER_THIS_MONTH_VIDEOS})
    opts = {**YDL_BASE, "extract_flat": True, "playlistend": max_results}
    with yt_dlp.YoutubeDL(opts) as ydl:
        info = ydl.extract_info(url, download=False)
    videos = []
    for entry in (info or {}).get("entries") or []:
        if entry and entry.get("id") and len(entry["id"]) == 11:
            videos.append((entry["id"], entry.get("title") or entry["id"], entry.get("view_count")))
    return videos[:max_results]


def too_old(upload_date, max_days):
    """upload_date like '2026-11-02'. Unknown dates are kept."""
    if not upload_date:
        return False
    d = datetime.date.fromisoformat(upload_date)
    return (datetime.date.today() - d).days > max_days


# ---------------------------------------------------------------------------
# Per-search records (for the spreadsheet)
# ---------------------------------------------------------------------------
def load_records():
    if VIDEOS_FILE.exists():
        try:
            return json.loads(VIDEOS_FILE.read_text(encoding="utf-8"))
        except ValueError:
            pass
    return {}


def save_records(records):
    VIDEOS_FILE.write_text(json.dumps(records, ensure_ascii=False, indent=1), encoding="utf-8")


def write_summary_csv(records, order):
    path = OUT_DIR / "summary.csv"
    with path.open("w", newline="", encoding="utf-8-sig") as f:  # utf-8-sig: opens right in Excel
        w = csv.writer(f)
        w.writerow(["Search rank", "Title", "Channel", "Link", "Upload date", "Length",
                    "Views", "Views per day", "Views counted on"])
        rank = {vid: n for n, vid in enumerate(order, 1)}
        for vid, r in sorted(records.items(), key=lambda kv: rank.get(kv[0], 10**6)):
            views = r.get("views")
            w.writerow([rank.get(vid, ""), r["title"], r.get("channel", ""), video_url(vid),
                        r.get("upload_date") or "", r.get("length", ""),
                        views if views is not None else "",
                        r.get("views_per_day") if r.get("views_per_day") is not None else "",
                        r.get("checked_on", "")])
    return path


# ---------------------------------------------------------------------------
# Notion sub-page for this search
# ---------------------------------------------------------------------------
def open_search_page(notion, term):
    """Point `notion` at a sub-page for this search (created once, then reused)."""
    if NOTION_PAGE_FILE.exists():
        page_id = NOTION_PAGE_FILE.read_text(encoding="utf-8").strip()
        try:
            page = notion.call("GET", f"/pages/{page_id}")
            if not page.get("archived") and not page.get("in_trash"):
                notion.page_id = page_id
                return False
        except NotionError:
            pass  # deleted or moved: make a new one
    today = time.strftime("%Y-%m-%d")
    page = notion.call("POST", "/pages", {
        "parent": {"page_id": notion.page_id},
        "properties": {"title": {"title": [{"type": "text",
                                            "text": {"content": f"{term} ({today})"[:1900]}}]}},
        "children": [{"object": "block", "type": "paragraph", "paragraph": {"rich_text": [
            {"type": "text", "text": {"content":
                f"YouTube search: \"{term}\" | Filter: uploaded this month | Run on {today}"[:1900]},
             "annotations": {"italic": True}}]}}],
    })
    notion.page_id = page["id"]
    NOTION_PAGE_FILE.write_text(page["id"], encoding="utf-8")
    return True


# ---------------------------------------------------------------------------
# Where to save (when run by hand)
# ---------------------------------------------------------------------------
def choose_out_dir(term):
    """Ask which video folder this is for; its 01-data/this-month/ is where /research looks."""
    folders = []
    if VIDEOS.exists():
        folders = sorted((p for p in VIDEOS.iterdir() if p.is_dir() and p.name != "_template"),
                         key=lambda p: p.stat().st_mtime, reverse=True)[:9]
    if folders:
        print("\nWhich video is this research for?")
        for n, p in enumerate(folders, 1):
            print(f"  {n}. {p.name}")
        print("  0. none of these (save in the 'search results' folder)")
        pick = input("Number (press Enter for 1): ").strip() or "1"
        if pick.isdigit() and 1 <= int(pick) <= len(folders):
            return folders[int(pick) - 1] / "01-data" / "this-month"
    return SEARCH_ROOT / f"{safe_filename(term)} ({time.strftime('%Y-%m-%d')})"


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def main():
    global OUT_DIR, THUMB_DIR, ERROR_LOG, NOTION_DONE_LOG, VIDEOS_FILE, NOTION_PAGE_FILE
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # titles with emoji, any console

    ap = argparse.ArgumentParser(description="Download transcripts of this month's YouTube uploads "
                                             "for a search term. Run with no arguments to be asked.")
    ap.add_argument("term", nargs="?", help="what to search for")
    ap.add_argument("--out", help="folder to save into, e.g. videos/2026-12-x/01-data/this-month")
    ap.add_argument("--max", type=int, default=DEFAULT_MAX_VIDEOS,
                    help=f"most transcripts to save (default {DEFAULT_MAX_VIDEOS})")
    ap.add_argument("--days", type=int, default=MAX_AGE_DAYS,
                    help=f"skip videos older than this many days (default {MAX_AGE_DAYS})")
    ap.add_argument("--notion", action="store_true", help="also add the videos to Notion (set it up by hand first)")
    ap.add_argument("--cookies-from-browser", metavar="BROWSER",
                    help="use your browser's YouTube login if YouTube blocks you (firefox, chrome...)")
    a = ap.parse_args()
    interactive = a.term is None
    if a.cookies_from_browser:
        YDL_BASE["cookiesfrombrowser"] = (a.cookies_from_browser,)

    print("=" * 60)
    print("  YouTube SEARCH Transcript Downloader")
    print("  (only videos uploaded this month)")
    print("=" * 60)

    if interactive:
        notion = setup_notion(interactive=True)
        term = " ".join(input("\nWhat do you want to search for on YouTube?\n> ").split())
        if not term:
            print("No search term entered.")
            return
        how_many = input(f"How many videos at most? (press Enter for {DEFAULT_MAX_VIDEOS}): ").strip()
        max_videos = int(how_many) if how_many.isdigit() and int(how_many) > 0 else DEFAULT_MAX_VIDEOS
    else:
        notion = setup_notion(interactive=False) if a.notion else None
        term = " ".join(a.term.split())
        max_videos = max(a.max, 1)

    if a.out:
        out = pathlib.Path(a.out)
        OUT_DIR = out if out.is_absolute() else ROOT / out
    elif interactive:
        OUT_DIR = choose_out_dir(term)
    else:
        OUT_DIR = SEARCH_ROOT / f"{safe_filename(term)} ({time.strftime('%Y-%m-%d')})"
    THUMB_DIR = OUT_DIR / "thumbnails"
    ERROR_LOG = OUT_DIR / "_errors.txt"
    NOTION_DONE_LOG = OUT_DIR / "_added_to_notion.txt"
    VIDEOS_FILE = OUT_DIR / "_videos.json"
    NOTION_PAGE_FILE = OUT_DIR / "_notion_page.txt"
    THUMB_DIR.mkdir(parents=True, exist_ok=True)
    in_notion = load_done_ids()
    records = load_records()

    print(f"\nSearching YouTube for: {term}  (uploaded this month)")
    try:
        videos = search_videos(term, max_videos * 2)  # extra results to make up for Shorts and old videos
        print(f"  Found {len(videos)} video(s).")
    except Exception as e:
        print(f"  The search didn't work: {short_reason(e)}")
        return

    if notion is not None and videos:
        try:
            created = open_search_page(notion, term)
            print("  Notion: " + ("created a sub-page for this search." if created
                                  else "continuing on this search's existing sub-page."))
        except NotionError as e:
            print("  Notion problem: " + explain_notion_error(e))
            print("  Skipping Notion this time (files are still saved).")
            notion = None

    seen, unique = set(), []
    for vid, title, views in videos:
        if vid not in seen:
            seen.add(vid)
            unique.append((vid, title, views))
    videos = unique

    if not videos:
        print("\nNo videos found. Try a broader search term.")
        return

    api = YouTubeTranscriptApi()
    ok = skipped = failed = 0
    thumbs = notion_added = notion_failed = too_old_count = too_short = 0
    blocked_in_a_row = 0
    backup_first = False  # switch order once we learn method A doesn't work here

    print(f"\nWorking until {max_videos} transcript(s) are saved...\n")
    for i, (vid, title, list_views) in enumerate(videos, 1):
        if ok + skipped >= max_videos:
            break
        base = f"{safe_filename(title)} [{vid}]"
        dest = OUT_DIR / f"{base}.txt"
        thumb_dest = THUMB_DIR / f"{base}.jpg"
        prefix = f"[{i}/{len(videos)}]"
        needs_notion = notion is not None and vid not in in_notion

        # ---- 1. transcript ------------------------------------------------
        if dest.exists():
            skipped += 1
            if not needs_notion and thumb_dest.exists():
                print(f"{prefix} already done - {title}")
                continue
            text = read_saved_transcript(dest)
            status = "transcript already saved"

        # ---- channel, length, views + upload date (one lookup, also reused for captions) ----
        info, info_error = None, None
        try:
            info = get_video_info(vid)
        except Exception as e:
            info_error = e
        info = info or {}
        views = info.get("view_count")
        if not isinstance(views, int):
            views = list_views if isinstance(list_views, int) else None
        upload_date = format_date(info.get("upload_date"))
        duration = info.get("duration")
        channel = info.get("channel") or info.get("uploader") or "unknown"
        stats_line = describe_stats(upload_date, views)

        if too_old(upload_date, a.days):
            too_old_count += 1
            print(f"{prefix} skipped, uploaded {upload_date} (older than {a.days} days) - {title}")
            time.sleep(DELAY_SECONDS)
            continue
        if not dest.exists() and MIN_SECONDS and isinstance(duration, (int, float)) and duration < MIN_SECONDS:
            too_short += 1
            print(f"{prefix} skipped, only {hms(duration)} long (a Short) - {title}")
            time.sleep(DELAY_SECONDS)
            continue

        if not dest.exists():
            methods = [("Method A (transcript-api)", lambda: method_api(api, vid)),
                       ("Method B (yt-dlp)", lambda: method_ytdlp(vid, info or None))]
            if backup_first:
                methods.reverse()

            text, errors = None, []
            for label, run in methods:
                try:
                    text = run()
                    if label.startswith("Method B") and errors:
                        backup_first = True
                    break
                except Exception as e:
                    errors.append((label, e))

            if not text:
                failed += 1
                if info_error is not None:
                    errors.append(("Video details (yt-dlp)", info_error))
                log_error(vid, title, errors)
                if all(looks_blocked(e) for _, e in errors):
                    blocked_in_a_row += 1
                    print(f"{prefix} BLOCKED by YouTube - {title}")
                    if blocked_in_a_row >= 3:
                        print("\nYouTube has temporarily blocked you. Wait an hour or two,")
                        print("then run this again with the same search. It will continue")
                        print("where it stopped. Or add --cookies-from-browser firefox.")
                        break
                else:
                    blocked_in_a_row = 0
                    pick = next((e for _, e in errors if isinstance(e, NoCaptions)), None) \
                        or next((e for l, e in errors if l.startswith("Method B")), errors[-1][1])
                    print(f"{prefix} failed - {title}\n         reason: {short_reason(pick)}")
                time.sleep(DELAY_SECONDS)
                continue

            header = [title, video_url(vid), f"Channel: {channel} | Length: {hms(duration)}", stats_line,
                      f"Picked because: YouTube search \"{term}\", uploaded this month, result #{i}"]
            body = textwrap.fill(text, WRAP, break_long_words=False, break_on_hyphens=False)
            dest.write_text("\n".join(header) + "\n\n" + body + "\n", encoding="utf-8")
            ok += 1
            blocked_in_a_row = 0
            status = "transcript saved"
        status += f", {views:,} views" if isinstance(views, int) else ""

        # ---- 2. thumbnail -------------------------------------------------
        thumb_url = download_thumbnail(vid, thumb_dest)
        if thumb_url:
            thumbs += 1
            status += ", thumbnail saved"
        else:
            status += ", no thumbnail"

        records[vid] = {"title": title, "channel": channel, "length": hms(duration),
                        "upload_date": upload_date, "views": views,
                        "views_per_day": views_per_day(upload_date, views),
                        "checked_on": time.strftime("%Y-%m-%d")}
        save_records(records)

        # ---- 3. Notion ----------------------------------------------------
        if needs_notion:
            try:
                notion.add_video(title, vid, thumb_url, text, stats_line)
                mark_done(vid)
                in_notion.add(vid)
                notion_added += 1
                status += ", added to Notion"
            except NotionError as e:
                notion_failed += 1
                status += ", NOT added to Notion"
                print(f"{prefix} {status} - {title}")
                print("         Notion problem: " + explain_notion_error(e))
                if e.status in (401, 403, 404):
                    print("         Stopping the Notion part for this run. Files are still saved.")
                    notion = None
                time.sleep(DELAY_SECONDS)
                continue

        print(f"{prefix} {status} - {title}")
        time.sleep(DELAY_SECONDS)

    combined = OUT_DIR / "_ALL_TRANSCRIPTS.txt"
    parts = [p.read_text(encoding="utf-8") for p in sorted(OUT_DIR.glob("*.txt"))
             if not p.name.startswith("_")]
    combined.write_text(("\n" + "-" * 60 + "\n\n").join(parts), encoding="utf-8")
    summary = write_summary_csv(records, [v[0] for v in videos])

    print("\n" + "=" * 60)
    print(f"  Done. New transcripts: {ok}   Already had: {skipped}   Failed: {failed}")
    print(f"  Thumbnails saved: {thumbs}")
    if too_old_count:
        print(f"  Skipped (older than {a.days} days): {too_old_count}")
    if too_short:
        print(f"  Skipped (Shorts, under {MIN_SECONDS} seconds): {too_short}")
    if notion_added or notion_failed:
        print(f"  Added to Notion: {notion_added}   Notion failures: {notion_failed}")
    print(f"  Files are in: {OUT_DIR}")
    print(f"  Everything in one file: {combined.name}")
    print(f"  Spreadsheet (open in Excel): {summary.name}")
    if failed:
        print(f"  Details on failures: {ERROR_LOG.name}")
    print("=" * 60)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nStopped.")
    if len(sys.argv) == 1:
        input("\nPress Enter to close...")
