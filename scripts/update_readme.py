#!/usr/bin/env python3
"""Fetch RSS/Atom feeds and update the On-Device AI for Mobile news.

What this script does:
1. Reads the sources listed in ``sources/feeds.json``.
2. Fetches recent articles from every enabled feed (a broken feed is skipped).
3. Appends articles that were never published before to the monthly archive
   in ``news/YYYY/YYYY-MM.md`` and refreshes ``news/README.md``.
4. Rewrites ONLY the block between ``<!-- NEWS-START -->`` and
   ``<!-- NEWS-END -->`` in ``README.md`` with the latest articles per category.

A file is written only when its content really changes, so the GitHub Actions
workflow commits nothing when there is no news.

Usage:
    python scripts/update_readme.py
"""

from __future__ import annotations

import calendar
import json
import re
import socket
import sys
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

import feedparser

ROOT = Path(__file__).resolve().parent.parent
FEEDS_FILE = ROOT / "sources" / "feeds.json"
README_FILE = ROOT / "README.md"
NEWS_DIR = ROOT / "news"
NEWS_INDEX_FILE = NEWS_DIR / "README.md"

NEWS_START = "<!-- NEWS-START -->"
NEWS_END = "<!-- NEWS-END -->"
INDEX_START = "<!-- INDEX-START -->"
INDEX_END = "<!-- INDEX-END -->"
ENTRIES_MARKER = "<!-- ENTRIES -->"

USER_AGENT = "OnDeviceAI-Mobile/1.0 (+https://github.com/asvpxvivien/OnDeviceAI-Mobile)"
TIMEOUT_SECONDS = 20

# Query parameters that only track clicks and would break duplicate detection.
TRACKING_PARAMS = {"source", "ref", "fbclid", "gclid"}

LINK_PATTERN = re.compile(r"\]\((https?://[^)\s]+)\)")


@dataclass
class Article:
    title: str
    url: str
    source: str
    category: str
    published: datetime
    official: bool = False


# --------------------------------------------------------------------------- #
# Helpers
# --------------------------------------------------------------------------- #


def log(message: str) -> None:
    print(message, flush=True)


def format_day(moment: datetime) -> str:
    """Return a date like '28 November 2026' (portable, no locale needed)."""
    return f"{moment.day} {calendar.month_name[moment.month]} {moment.year}"


def format_short_day(moment: datetime) -> str:
    """Return a date like '28 Nov 2026'."""
    return f"{moment.day} {calendar.month_abbr[moment.month]} {moment.year}"


def normalize_url(url: str) -> str:
    """Remove tracking parameters and fragments so duplicates are detected."""
    parts = urlsplit(url.strip())
    query = [
        (key, value)
        for key, value in parse_qsl(parts.query, keep_blank_values=True)
        if key.lower() not in TRACKING_PARAMS and not key.lower().startswith("utm_")
    ]
    url = urlunsplit((parts.scheme, parts.netloc, parts.path, urlencode(query), ""))
    # Parentheses and spaces would end a Markdown link early: percent-encode them.
    return url.replace("(", "%28").replace(")", "%29").replace(" ", "%20")


def clean_title(title: str) -> str:
    """Collapse whitespace and escape characters that break Markdown links.

    Feed titles come from third parties (anyone can publish on DEV), so ``<``
    and ``>`` are escaped: a title can never inject HTML or a fake
    ``<!-- NEWS-END -->`` marker into the README."""
    title = " ".join(title.split())
    title = title.replace("<", "&lt;").replace(">", "&gt;")
    return title.replace("[", "\\[").replace("]", "\\]")


def write_if_changed(path: Path, content: str) -> bool:
    """Write ``content`` to ``path`` only if it differs. Return True if written."""
    if path.exists() and path.read_text(encoding="utf-8") == content:
        return False
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8", newline="\n")
    return True


# --------------------------------------------------------------------------- #
# Configuration and fetching
# --------------------------------------------------------------------------- #


def load_config() -> dict:
    """Load sources/feeds.json. An invalid file is a real error: fail loudly."""
    config = json.loads(FEEDS_FILE.read_text(encoding="utf-8"))
    settings = {
        "max_age_days": 30,
        "max_new_per_source": 3,
        "readme_official_per_category": 4,
        "readme_community_per_category": 2,
        "readme_items_per_source": 1,
    }
    settings.update(config.get("settings", {}))
    config["settings"] = settings
    return config


def entry_date(entry) -> datetime | None:
    parsed = entry.get("published_parsed") or entry.get("updated_parsed")
    if not parsed:
        return None
    return datetime.fromtimestamp(calendar.timegm(parsed), tz=timezone.utc)


def include_pattern(words: list[str]) -> re.Pattern | None:
    """Build a regex matching any of ``words`` as a whole word (so 'AI' would
    not match 'maintain'). Return None when the list is empty."""
    if not words:
        return None
    alternatives = "|".join(re.escape(word) for word in words)
    return re.compile(rf"(?<!\w)(?:{alternatives})(?!\w)", re.IGNORECASE)


def fetch_feed(feed: dict, oldest: datetime, now: datetime) -> list[Article]:
    """Fetch one feed. Any error is logged and an empty list is returned."""
    name = feed["name"]
    try:
        parsed = feedparser.parse(feed["url"], agent=USER_AGENT)
    except Exception as error:  # network or parser crash: skip this source
        log(f"  [skip] {name}: {error}")
        return []

    status = parsed.get("status")
    if status and status >= 400:
        log(f"  [skip] {name}: HTTP {status}")
        return []
    if not parsed.entries:
        reason = parsed.get("bozo_exception", "no entries")
        log(f"  [skip] {name}: {reason}")
        return []

    # Optional: skip titles containing one of these words (case-insensitive).
    excluded = [word.lower() for word in feed.get("exclude", [])]
    # Optional: keep only titles containing one of these words (whole words,
    # case-insensitive). Used for general blogs that only sometimes talk about
    # on-device AI.
    included = include_pattern(feed.get("include", []))

    articles = []
    for entry in parsed.entries:
        title = entry.get("title", "").strip()
        link = entry.get("link", "").strip()
        published = entry_date(entry)
        if not title or not link.startswith("http") or published is None:
            continue
        if any(word in title.lower() for word in excluded):
            continue
        if included and not included.search(title):
            continue
        if not oldest <= published <= now + timedelta(days=1):
            continue
        articles.append(
            Article(
                title=clean_title(title),
                url=normalize_url(link),
                source=name,
                category=feed["category"],
                published=published,
                official=feed.get("type") == "official",
            )
        )
    log(f"  [ok]   {name}: {len(articles)} recent article(s)")
    return articles


def fetch_all(config: dict, now: datetime) -> list[Article]:
    oldest = now - timedelta(days=config["settings"]["max_age_days"])
    articles: list[Article] = []
    seen: set[str] = set()
    for feed in config["feeds"]:
        if not feed.get("enabled", True):
            continue
        for article in fetch_feed(feed, oldest, now):
            if article.url in seen:  # same article published in two feeds
                continue
            seen.add(article.url)
            articles.append(article)
    articles.sort(key=lambda a: a.published, reverse=True)
    return articles


# --------------------------------------------------------------------------- #
# Archive (news/)
# --------------------------------------------------------------------------- #


def archived_urls() -> set[str]:
    """Every URL already published in the archive, to never repeat an article."""
    urls: set[str] = set()
    for path in NEWS_DIR.glob("*/*.md"):
        urls.update(LINK_PATTERN.findall(path.read_text(encoding="utf-8")))
    return urls


def select_new(articles: list[Article], known: set[str], per_source: int) -> list[Article]:
    """Look only at the ``per_source`` newest articles of each source and keep
    those not archived yet. Older articles are ignored, so busy feeds cannot
    flood the archive run after run."""
    counts: dict[str, int] = {}
    selected = []
    for article in articles:  # already sorted newest first
        counts[article.source] = counts.get(article.source, 0) + 1
        if counts[article.source] > per_source:
            continue
        if article.url not in known:
            selected.append(article)
    return selected


def article_line(article: Article) -> str:
    return (
        f"- [{article.title}]({article.url}) — {article.source}"
        f" · {format_short_day(article.published)}"
    )


def update_archive(new_articles: list[Article], categories: list[dict], now: datetime) -> Path:
    month_file = NEWS_DIR / f"{now:%Y}" / f"{now:%Y-%m}.md"
    if month_file.exists():
        content = month_file.read_text(encoding="utf-8")
    else:
        content = (
            f"# On-Device AI News — {calendar.month_name[now.month]} {now.year}\n\n"
            "[← Back to the archive index](../README.md)\n\n"
            "Newest updates first.\n\n"
            f"{ENTRIES_MARKER}\n"
        )

    day_heading = f"## {format_day(now)}"
    head, rest = content.split(ENTRIES_MARKER, 1)

    # If today already has a section (earlier run), merge into it.
    existing: dict[str, list[str]] = {}
    if rest.lstrip().startswith(day_heading + "\n"):
        today, sep, older = rest.lstrip()[len(day_heading):].partition("\n## ")
        rest = sep.lstrip("\n") + older
        # Keyed by category name, so older headings (e.g. with an emoji) still merge.
        names = [c["name"] for c in categories]
        current = None
        for line in today.splitlines():
            if line.startswith("### "):
                title = line[4:].strip()
                current = next((n for n in names if title.endswith(n)), title)
            elif line.startswith("- [") and current:
                existing.setdefault(current, []).append(line)

    lines = [day_heading, ""]
    for category in categories:
        heading = f"### {category['name']}"
        items = [article_line(a) for a in new_articles if a.category == category["name"]]
        items += existing.get(category["name"], [])
        if not items:
            continue
        lines += [heading, ""] + items + [""]
    section = "\n".join(lines)

    content = f"{head}{ENTRIES_MARKER}\n\n{section}\n{rest.lstrip()}"
    content = re.sub(r"\n{3,}", "\n\n", content).rstrip("\n") + "\n"
    write_if_changed(month_file, content)
    return month_file


def update_index() -> bool:
    """Regenerate the list of monthly archive files in news/README.md."""
    month_files = sorted(NEWS_DIR.glob("*/*.md"), reverse=True)
    lines: list[str] = []
    current_year = None
    for path in month_files:
        year, month = path.stem.split("-")
        if year != current_year:
            if current_year is not None:
                lines.append("")
            lines += [f"### {year}", ""]
            current_year = year
        count = sum(1 for line in path.read_text(encoding="utf-8").splitlines()
                    if line.startswith("- ["))
        month_name = calendar.month_name[int(month)]
        lines.append(f"- [{month_name} {year}]({year}/{path.name}) — {count} articles")
    block = "\n".join(lines) if lines else "_No archive yet._"

    content = NEWS_INDEX_FILE.read_text(encoding="utf-8")
    return write_if_changed(NEWS_INDEX_FILE, replace_block(content, INDEX_START, INDEX_END, block))


# --------------------------------------------------------------------------- #
# README
# --------------------------------------------------------------------------- #


def replace_block(content: str, start: str, end: str, block: str) -> str:
    """Replace what is between two markers, leaving everything else untouched."""
    start_index = content.find(start)
    end_index = content.find(end)
    if start_index == -1 or end_index == -1 or end_index < start_index:
        raise ValueError(f"Markers {start} / {end} not found or in the wrong order.")
    before = content[: start_index + len(start)]
    after = content[end_index:]
    return f"{before}\n{block}\n{after}"


def pick(articles: list[Article], limit: int, per_source: int) -> list[Article]:
    """Take up to ``limit`` articles (newest first), at most ``per_source`` per source."""
    counts: dict[str, int] = {}
    picked = []
    for article in articles:
        if len(picked) >= limit:
            break
        if counts.get(article.source, 0) >= per_source:
            continue
        counts[article.source] = counts.get(article.source, 0) + 1
        picked.append(article)
    return picked


def build_readme_list(articles: list[Article], config: dict) -> str:
    """Official sources first, then community articles. If a category lacks
    official news, community articles fill the remaining slots."""
    settings = config["settings"]
    per_source = settings["readme_items_per_source"]
    total = settings["readme_official_per_category"] + settings["readme_community_per_category"]
    parts = []
    for category in config["categories"]:
        in_category = [a for a in articles if a.category == category["name"]]
        official = pick([a for a in in_category if a.official],
                        settings["readme_official_per_category"], per_source)
        community = pick([a for a in in_category if not a.official],
                         total - len(official), per_source)
        items = [article_line(a) for a in official + community]
        if items:
            parts.append(f"### {category['name']}\n\n" + "\n".join(items))
    return "\n\n".join(parts)


def update_readme(articles: list[Article], config: dict, now: datetime) -> bool:
    content = README_FILE.read_text(encoding="utf-8")
    news_list = build_readme_list(articles, config)

    # Only the article list matters: if it is the same, keep the old timestamp
    # so that nothing changes and no commit is created.
    current_block = content.split(NEWS_START, 1)[-1].split(NEWS_END, 1)[0]
    if news_list and news_list in current_block:
        return False

    header = (
        f"_Last automatic update: {format_day(now)} · "
        "[Browse the full archive →](news/README.md)_"
    )
    block = f"{header}\n\n{news_list}"
    return write_if_changed(README_FILE, replace_block(content, NEWS_START, NEWS_END, block))


# --------------------------------------------------------------------------- #
# Entry point
# --------------------------------------------------------------------------- #


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    socket.setdefaulttimeout(TIMEOUT_SECONDS)

    config = load_config()
    now = datetime.now(timezone.utc).replace(second=0, microsecond=0)

    log("Fetching feeds...")
    articles = fetch_all(config, now)
    if not articles:
        log("No article fetched (network issue?). Nothing is changed.")
        return 0

    new_articles = select_new(articles, archived_urls(), config["settings"]["max_new_per_source"])
    log(f"{len(articles)} recent article(s), {len(new_articles)} new.")

    if new_articles:
        month_file = update_archive(new_articles, config["categories"], now)
        log(f"Archive updated: {month_file.relative_to(ROOT).as_posix()}")
    if update_index():
        log("Archive index updated: news/README.md")
    if update_readme(articles, config, now):
        log("README.md updated.")
    else:
        log("README.md unchanged.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
