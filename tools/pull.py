#!/usr/bin/env python3
"""YouTube data puller for the script pipeline. No AI and no API keys: it uses yt-dlp.

Competitor research for one video (writes into that video's 01-data folder):
    .venv/Scripts/python tools/pull.py competitors "morning routine" --out videos/2026-12-morning-routine/01-data

Client setup, run once (fills client/examples with the client's most-viewed transcripts):
    .venv/Scripts/python tools/pull.py client https://www.youtube.com/@ClientHandle

The client's own videos on a keyword, most viewed first (what they already covered, and their stories):
    .venv/Scripts/python tools/pull.py client-topic "morning routine" --out videos/2026-12-morning-routine/01-data/client

One video's transcript (what the client actually said, for /learn):
    .venv/Scripts/python tools/pull.py video https://youtu.be/VIDEO_ID --out videos/2026-12-morning-routine/08-recorded.md

How competitors are chosen
  1. Search the keyword and keep long-form videos (Shorts and teasers are dropped).
  2. Rank channels by their best result for the keyword and keep the top --channels.
  3. Read each channel's last --recent uploads and work out its median views.
  4. Outlier score = a video's views / its channel's median. 3.0 means three times the
     channel's usual video, which says the topic or angle worked, not just that the
     channel is big. Videos younger than a week are left out of the medians and the
     outlier ranking, because they have not finished collecting views.
  5. Save transcripts for the top keyword results (on-topic, proven) and the top recent
     outliers (what is working for these channels right now).
"""
from __future__ import annotations

import argparse
import csv
import json
import statistics
import sys
import textwrap
import time
import urllib.parse
from datetime import datetime, timezone
from pathlib import Path

import yt_dlp

ROOT = Path(__file__).resolve().parent.parent
CLIENT_DIR = ROOT / "client"
CLIENT_CHANNEL = CLIENT_DIR / "channel.json"
CLIENT_RECENT = CLIENT_DIR / "recent.csv"

MIN_AGE_DAYS = 7      # younger videos are still collecting views
MIN_DURATION = 90     # seconds; anything shorter is a Short or a teaser
PAUSE = 1.5           # seconds between transcript requests, to stay polite


def log(msg: str) -> None:
    print(msg, flush=True)


def make_ydl(cookies_browser: str | None, **extra) -> yt_dlp.YoutubeDL:
    opts = {
        "quiet": True,
        "no_warnings": True,
        "skip_download": True,
        "ignoreerrors": True,
        "extract_flat": "in_playlist",
        # Gives flat channel listings an approximate upload date ("3 weeks ago").
        "extractor_args": {"youtubetab": {"approximate_date": [""]}},
    }
    if cookies_browser:
        opts["cookiesfrombrowser"] = (cookies_browser,)
    opts.update(extra)
    return yt_dlp.YoutubeDL(opts)


# ---------------------------------------------------------------- YouTube reads

def search(keyword: str, n: int, cookies: str | None) -> list[dict]:
    with make_ydl(cookies) as ydl:
        info = ydl.extract_info(f"ytsearch{n}:{keyword}", download=False) or {}
    return [e for e in info.get("entries") or [] if e]


def channel_uploads(channel_url: str, n: int, cookies: str | None) -> tuple[dict, list[dict]]:
    url = channel_url.rstrip("/")
    if not url.endswith("/videos"):
        url += "/videos"
    with make_ydl(cookies, playlistend=n) as ydl:
        info = ydl.extract_info(url, download=False) or {}
    return info, [e for e in info.get("entries") or [] if e]


def pick_track(tracks: dict, prefer: list[str]) -> tuple[str, str] | None:
    """Return (language key, json3 url) for the first preferred language that has json3."""
    keys = [k for k in prefer if k in tracks]
    keys += [k for k in tracks if k.startswith("en") and k not in keys and "-" in k and k != "en-orig"]
    for key in keys:
        for fmt in tracks.get(key) or []:
            if fmt.get("ext") == "json3" and fmt.get("url"):
                return key, fmt["url"]
    return None


def json3_to_text(raw: str) -> str:
    events = json.loads(raw).get("events") or []
    lines = []
    for ev in events:
        segs = ev.get("segs") or []
        line = "".join(s.get("utf8", "") for s in segs).strip()
        if line:
            lines.append(line)
    return " ".join(" ".join(lines).split())


def fetch_video(video_id: str, ydl: yt_dlp.YoutubeDL) -> dict | None:
    """Full metadata plus an English transcript, or None when there is no usable one."""
    info = ydl.extract_info(f"https://www.youtube.com/watch?v={video_id}", download=False, process=False)
    if not info:
        return None
    track = pick_track(info.get("subtitles") or {}, ["en", "en-US", "en-GB"])
    source = "creator captions"
    if not track:
        track = pick_track(info.get("automatic_captions") or {}, ["en-orig", "en"])
        source = "auto captions"
        if track and track[0] == "en" and "en-orig" not in (info.get("automatic_captions") or {}):
            source = "auto captions, machine-translated to English"
    if not track:
        return None
    raw = ydl.urlopen(track[1]).read().decode("utf-8", "replace")
    text = json3_to_text(raw)
    if len(text.split()) < 150:
        return None
    info["_transcript"] = text
    info["_transcript_source"] = f"{source} ({track[0]})"
    return info


# ---------------------------------------------------------------- helpers

def age_days(entry: dict) -> float | None:
    ts = entry.get("timestamp") or entry.get("release_timestamp")
    if not ts:
        return None
    return (datetime.now(timezone.utc).timestamp() - ts) / 86400


def is_long_form(entry: dict) -> bool:
    url = entry.get("url") or ""
    return "/shorts/" not in url and (entry.get("duration") or 0) >= MIN_DURATION


def mature(entry: dict) -> bool:
    age = age_days(entry)
    return age is None or age >= MIN_AGE_DAYS


def median_views(entries: list[dict]) -> float | None:
    views = [e["view_count"] for e in entries if e.get("view_count") and mature(e)]
    if len(views) < 3:
        views = [e["view_count"] for e in entries if e.get("view_count")]
    return statistics.median(views) if views else None


def hms(seconds) -> str:
    if seconds is None:
        return "?"
    seconds = int(seconds)
    h, rest = divmod(seconds, 3600)
    m, s = divmod(rest, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def date_of(entry: dict) -> str:
    if entry.get("upload_date"):
        d = entry["upload_date"]
        return f"{d[:4]}-{d[4:6]}-{d[6:]}"
    ts = entry.get("timestamp")
    return "~" + datetime.fromtimestamp(ts, timezone.utc).strftime("%Y-%m-%d") if ts else "?"


def num(n) -> str:
    return f"{int(n):,}" if n else "?"


def write_csv(path: Path, rows: list[dict]) -> None:
    if not rows:
        return
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def save_transcript(path: Path, info: dict, extra: list[str]) -> None:
    chapters = info.get("chapters") or []
    head = [
        f"# {info.get('title')}",
        f"Channel: {info.get('channel') or info.get('uploader')} | Views: {num(info.get('view_count'))} "
        f"| Uploaded: {date_of(info)} | Length: {hms(info.get('duration'))}",
        f"URL: https://youtu.be/{info['id']}",
        *extra,
        f"Transcript source: {info['_transcript_source']}",
    ]
    if chapters:
        head.append("Chapters: " + " / ".join(f"{hms(c.get('start_time'))} {c.get('title')}" for c in chapters))
    body = textwrap.fill(info["_transcript"], 110)
    path.write_text("\n".join(head) + "\n---\n" + body + "\n", encoding="utf-8")


def load_client() -> dict | None:
    if CLIENT_CHANNEL.exists():
        return json.loads(CLIENT_CHANNEL.read_text(encoding="utf-8"))
    return None


# ---------------------------------------------------------------- commands

def cmd_competitors(a: argparse.Namespace) -> None:
    out = Path(a.out)
    tdir = out / "transcripts"
    tdir.mkdir(parents=True, exist_ok=True)
    client = load_client()
    skip_id = client.get("id") if client else None

    log(f'Searching "{a.keyword}" ({a.search} results)...')
    hits = [e for e in search(a.keyword, a.search, a.cookies_from_browser) if is_long_form(e)]
    hits = [e for e in hits if e.get("channel_id") != skip_id]
    if not hits:
        sys.exit("No long-form results. Try a broader keyword.")

    best_by_channel: dict[str, dict] = {}
    hit_count: dict[str, int] = {}
    for e in hits:
        cid = e.get("channel_id")
        if not cid:
            continue
        hit_count[cid] = hit_count.get(cid, 0) + 1
        if cid not in best_by_channel or (e.get("view_count") or 0) > (best_by_channel[cid].get("view_count") or 0):
            best_by_channel[cid] = e
    # Read twice as many candidates as needed, then keep the ones whose *typical* video does
    # well. One viral video on an otherwise quiet channel does not make it a competitor.
    candidates = sorted(best_by_channel.values(), key=lambda e: e.get("view_count") or 0, reverse=True)[: a.channels * 2]
    log(f"{len(hits)} long-form results from {len(best_by_channel)} channels; reading {len(candidates)} candidates.")

    read = []
    for i, hit in enumerate(candidates, 1):
        url = hit.get("channel_url") or f"https://www.youtube.com/channel/{hit['channel_id']}"
        log(f"  [{i}/{len(candidates)}] {hit.get('channel')}: last {a.recent} uploads")
        info, uploads = channel_uploads(url, a.recent, a.cookies_from_browser)
        uploads = [u for u in uploads if is_long_form(u)]
        read.append((hit, url, info, uploads, median_views(uploads)))
    read.sort(key=lambda r: r[4] or 0, reverse=True)
    kept = read[: a.channels]
    log(f"Kept {len(kept)} channels with the highest median views.")

    channel_rows, recent = [], []
    for hit, url, info, uploads, med in kept:
        hits_here = hit_count.get(hit["channel_id"], 0)
        channel_rows.append({
            "channel": hit.get("channel"),
            "url": url,
            "subscribers": info.get("channel_follower_count") or "",
            "median_views_recent": int(med) if med else "",
            "uploads_read": len(uploads),
            "keyword_results": hits_here,
            "best_keyword_video_views": hit.get("view_count") or "",
            "best_keyword_video": hit.get("title"),
        })
        for u in uploads:
            # Videos under MIN_AGE_DAYS old are still collecting views, so they get no score:
            # a 2-day-old video at 0.3x isn't underperforming.
            score = (u["view_count"] / med) if med and u.get("view_count") and mature(u) else None
            recent.append({
                "channel": hit.get("channel"),
                "title": u.get("title"),
                "views": u.get("view_count") or "",
                "outlier": round(score, 2) if score else "",
                "uploaded": date_of(u) + ("" if mature(u) else f" (under {MIN_AGE_DAYS} days old, not scored)"),
                "length": hms(u.get("duration")),
                "url": f"https://youtu.be/{u['id']}",
                "_id": u["id"],
                "_mature": mature(u),
                "_median": med,
                "_niche": hits_here >= 2,
            })

    medians = {r["channel"]: r["_median"] for r in recent}
    search_rows = []
    for rank, e in enumerate(sorted(hits, key=lambda e: e.get("view_count") or 0, reverse=True), 1):
        med = medians.get(e.get("channel"))
        search_rows.append({
            "rank_by_views": rank,
            "title": e.get("title"),
            "channel": e.get("channel"),
            "views": e.get("view_count") or "",
            "outlier": round(e["view_count"] / med, 2) if med and e.get("view_count") else "",
            "length": hms(e.get("duration")),
            "url": f"https://youtu.be/{e['id']}",
            "_id": e["id"],
        })

    # Transcripts: top keyword results by views, then top recent outliers.
    picks: list[tuple[str, str]] = []
    seen: set[str] = set()
    for r in search_rows:
        if len([p for p in picks if p[1].startswith("keyword")]) >= a.topic_transcripts:
            break
        picks.append((r["_id"], f"keyword result #{r['rank_by_views']} by views"))
        seen.add(r["_id"])
    outliers = sorted((r for r in recent if r["_mature"] and r["outlier"] != ""), key=lambda r: r["outlier"], reverse=True)
    # Prefer outliers from niche channels (2+ results for the keyword): a big general channel's
    # hit is usually off-topic. Fall back to everyone when the niche ones run out.
    ordered = [r for r in outliers if r["_niche"]] + [r for r in outliers if not r["_niche"]]
    outlier_rank = 0
    for r in ordered:
        if outlier_rank >= a.outlier_transcripts:
            break
        if r["_id"] in seen:
            continue
        outlier_rank += 1
        picks.append((r["_id"], f"recent outlier #{outlier_rank} ({r['outlier']}x its channel's median)"))
        seen.add(r["_id"])

    log(f"Fetching {len(picks)} transcripts...")
    saved = []
    with make_ydl(a.cookies_from_browser, extract_flat=False) as ydl:
        for n, (vid, why) in enumerate(picks, 1):
            info = fetch_video(vid, ydl)
            if not info:
                log(f"  [{n}/{len(picks)}] {vid}: no usable English transcript, skipped")
                continue
            med = medians.get(info.get("channel"))
            extra = [f"Picked because: {why}"]
            if med and info.get("view_count"):
                extra.append(f"Outlier: {info['view_count'] / med:.1f}x this channel's median views ({num(med)})")
            name = f"{len(saved) + 1:02d}-{vid}.txt"
            save_transcript(tdir / name, info, extra)
            saved.append((name, info, why))
            log(f"  [{n}/{len(picks)}] {info.get('title')[:70]}")
            time.sleep(PAUSE)

    strip = lambda rows: [{k: v for k, v in r.items() if not k.startswith("_")} for r in rows]
    write_csv(out / "search.csv", strip(search_rows))
    write_csv(out / "channels.csv", channel_rows)
    write_csv(out / "recent.csv", strip(sorted(recent, key=lambda r: (r["outlier"] or 0), reverse=True)))

    # A compact overview for the research model and for you.
    md = [
        f"# Competitor data: {a.keyword}",
        f"Pulled {datetime.now().strftime('%Y-%m-%d %H:%M')}. Outlier = views / that channel's median views "
        f"over its last {a.recent} long-form uploads (videos under {MIN_AGE_DAYS} days old excluded).",
        "",
        "## Top keyword results by views",
        "| # | Title | Channel | Views | Outlier |",
        "|---|---|---|---|---|",
        *[f"| {r['rank_by_views']} | {r['title']} | {r['channel']} | {num(r['views'])} | {r['outlier'] or '?'} |" for r in search_rows[:25]],
        "",
        "## Competitor channels",
        "| Channel | Subscribers | Median views (recent) | Keyword results | Best keyword video |",
        "|---|---|---|---|---|",
        *[f"| {c['channel']} | {num(c['subscribers'])} | {num(c['median_views_recent'])} | {c['keyword_results']} | {c['best_keyword_video']} ({num(c['best_keyword_video_views'])}) |" for c in channel_rows],
        "",
        "## Their recent uploads, strongest outliers first",
        "| Title | Channel | Views | Outlier | Uploaded |",
        "|---|---|---|---|---|",
        *[f"| {r['title']} | {r['channel']} | {num(r['views'])} | {r['outlier']} | {r['uploaded']} |" for r in outliers[:40]],
        "",
        "## Transcripts saved",
        *[f"- transcripts/{name}: {info.get('title')} ({info.get('channel')}), {why}" for name, info, why in saved],
    ]
    if CLIENT_RECENT.exists():
        with CLIENT_RECENT.open(encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        md += ["", f"## The client's own recent uploads ({client.get('name') if client else 'client'})",
               "| Title | Views | Uploaded |", "|---|---|---|",
               *[f"| {r['title']} | {num(r['views'])} | {r['uploaded']} |" for r in rows]]
    (out / "summary.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    log(f"Done: {len(saved)} transcripts, {len(recent)} recent uploads, {len(search_rows)} keyword results -> {out}")


def cmd_client(a: argparse.Namespace) -> None:
    log(f"Reading the client's last {a.recent} uploads...")
    info, uploads = channel_uploads(a.url, a.recent, a.cookies_from_browser)
    uploads = [u for u in uploads if is_long_form(u)]
    if not uploads:
        sys.exit("No long-form uploads found. Check the channel URL.")
    CLIENT_DIR.mkdir(exist_ok=True)
    channel = {
        "name": info.get("channel") or info.get("uploader") or info.get("title"),
        "id": info.get("channel_id") or info.get("id"),
        "url": a.url,
    }
    CLIENT_CHANNEL.write_text(json.dumps(channel, indent=2), encoding="utf-8")
    write_csv(CLIENT_RECENT, [{
        "title": u.get("title"), "views": u.get("view_count") or "", "uploaded": date_of(u),
        "length": hms(u.get("duration")), "url": f"https://youtu.be/{u['id']}",
    } for u in uploads])

    best = sorted((u for u in uploads if mature(u)), key=lambda u: u.get("view_count") or 0, reverse=True)
    exdir = CLIENT_DIR / "examples"
    exdir.mkdir(exist_ok=True)
    saved = 0
    with make_ydl(a.cookies_from_browser, extract_flat=False) as ydl:
        for u in best:
            if saved >= a.top:
                break
            vinfo = fetch_video(u["id"], ydl)
            if not vinfo:
                log(f"  {u.get('title')[:70]}: no usable English transcript, skipped")
                continue
            saved += 1
            save_transcript(exdir / f"{saved:02d}-{u['id']}.txt", vinfo, [f"Picked because: #{saved} by views of the last {a.recent} uploads"])
            log(f"  saved {u.get('title')[:70]}")
            time.sleep(PAUSE)
    log(f"Done: {channel['name']} saved to client/channel.json, {len(uploads)} uploads in client/recent.csv, "
        f"{saved} transcripts in client/examples/. Swap any for videos the client is proudest of.")


def cmd_client_topic(a: argparse.Namespace) -> None:
    """The client's own videos on this keyword, most viewed first: what they already covered, and stories."""
    client = load_client()
    if not client:
        log("No client/channel.json yet (run /build-voice first), so the client's own videos were skipped.")
        return
    url = client["url"].rstrip("/")
    for tab in ("/videos", "/featured", "/streams", "/shorts"):
        if url.endswith(tab):
            url = url[: -len(tab)]
    log(f"Searching {client['name']}'s channel for: {a.keyword}")
    with make_ydl(a.cookies_from_browser, playlistend=a.search) as ydl:
        info = ydl.extract_info(f"{url}/search?query={urllib.parse.quote(a.keyword)}", download=False) or {}
    hits = [e for e in info.get("entries") or [] if e and len(e.get("id") or "") == 11
            and "/shorts/" not in (e.get("url") or "") and (e.get("duration") or MIN_DURATION) >= MIN_DURATION]
    hits.sort(key=lambda e: e.get("view_count") or 0, reverse=True)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    if not hits:
        log(f"The client has no long videos matching '{a.keyword}'. Nothing saved; that's fine.")
        return
    write_csv(out / "videos.csv", [{
        "title": e.get("title"), "views": e.get("view_count") or "", "uploaded": date_of(e),
        "length": hms(e.get("duration")), "url": f"https://youtu.be/{e['id']}",
    } for e in hits])
    saved = 0
    with make_ydl(a.cookies_from_browser, extract_flat=False) as ydl:
        for e in hits:
            if saved >= a.top:
                break
            vinfo = fetch_video(e["id"], ydl)
            if not vinfo or (vinfo.get("duration") or MIN_DURATION) < MIN_DURATION:
                continue
            saved += 1
            save_transcript(out / f"{saved:02d}-{e['id']}.txt", vinfo,
                            [f"Picked because: the client's own video, #{saved} by views for '{a.keyword}'"])
            log(f"  saved {(e.get('title') or '')[:70]}")
            time.sleep(PAUSE)
    log(f"Done: {len(hits)} of the client's videos match, {saved} transcripts -> {out}")


def cmd_video(a: argparse.Namespace) -> None:
    vid = a.url.split("v=")[-1].split("&")[0] if "v=" in a.url else a.url.rstrip("/").split("/")[-1].split("?")[0]
    with make_ydl(a.cookies_from_browser, extract_flat=False) as ydl:
        info = fetch_video(vid, ydl)
    if not info:
        sys.exit("No usable English transcript for that video yet (captions can take a few hours after upload).")
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    save_transcript(out, info, ["Picked because: the client's published version of this script"])
    log(f"Saved {info.get('title')} -> {out}")


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)

    c = sub.add_parser("competitors", help="pull competitor data for one video")
    c.add_argument("keyword")
    c.add_argument("--out", required=True, help="the video's 01-data folder")
    c.add_argument("--search", type=int, default=60, help="search results to read (default 60)")
    c.add_argument("--channels", type=int, default=15, help="competitor channels to keep (default 15)")
    c.add_argument("--recent", type=int, default=15, help="recent uploads per channel (default 15)")
    c.add_argument("--topic-transcripts", type=int, default=10, help="transcripts of top keyword results (default 10)")
    c.add_argument("--outlier-transcripts", type=int, default=5, help="transcripts of top recent outliers (default 5)")
    c.add_argument("--cookies-from-browser", help="e.g. chrome or firefox, only if YouTube starts asking to sign in")
    c.set_defaults(func=cmd_competitors)

    k = sub.add_parser("client", help="save the client's channel, recent uploads and best transcripts")
    k.add_argument("url", help="client channel URL, e.g. https://www.youtube.com/@handle")
    k.add_argument("--recent", type=int, default=30, help="recent uploads to read (default 30)")
    k.add_argument("--top", type=int, default=5, help="transcripts to save as examples (default 5)")
    k.add_argument("--cookies-from-browser", help="e.g. chrome or firefox")
    k.set_defaults(func=cmd_client)

    t = sub.add_parser("client-topic", help="the client's own videos on a keyword, most viewed first, with transcripts")
    t.add_argument("keyword")
    t.add_argument("--out", required=True, help="e.g. videos/2026-12-topic/01-data/client")
    t.add_argument("--search", type=int, default=30, help="channel search results to read (default 30)")
    t.add_argument("--top", type=int, default=5, help="transcripts to save (default 5)")
    t.add_argument("--cookies-from-browser", help="e.g. chrome or firefox")
    t.set_defaults(func=cmd_client_topic)

    v = sub.add_parser("video", help="save one video's transcript, e.g. the client's published version for /learn")
    v.add_argument("url")
    v.add_argument("--out", required=True, help="e.g. videos/2026-12-topic/08-recorded.md")
    v.add_argument("--cookies-from-browser", help="e.g. chrome or firefox")
    v.set_defaults(func=cmd_video)

    a = p.parse_args()
    a.func(a)


if __name__ == "__main__":
    main()
