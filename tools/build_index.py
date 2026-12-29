#!/usr/bin/env python3
"""
Build a fast SQLite FTS5 search index and plain-text summaries from the
exported Discord HTML channels in ./discord_channels/.

Outputs (written to ./index/):
  - discord_index.db   : SQLite FTS5 full-text index of all messages & threads
  - dev_log_recent.txt : Plain-text chronological dump of v2.2.24+ patch notes
  - announcements.txt  : Plain-text dump of official announcements`

Zero external dependencies (Python 3 standard library only).
"""

import re
import json
import sqlite3
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DISCORD_DIR = REPO_ROOT / "discord_channels"
INDEX_DIR = REPO_ROOT / "index"
DB_PATH = INDEX_DIR / "discord_index.db"


def parse_iso_date(ts: str) -> str:
    """Convert Discord export timestamps like '12/20/2026 5:31 PM' to '2026-12-20'."""
    ts = ts.strip()
    if not ts:
        return ""
    for fmt in ("%m/%d/%Y %I:%M %p", "%m/%d/%Y %H:%M", "%Y-%m-%d %H:%M"):
        try:
            return datetime.strptime(ts, fmt).strftime("%Y-%m-%d")
        except ValueError:
            continue
    m = re.search(r"(\d{1,2})/(\d{1,2})/(\d{4})", ts)
    if m:
        mo, dy, yr = int(m.group(1)), int(m.group(2)), int(m.group(3))
        return f"{yr:04d}-{mo:02d}-{dy:02d}"
    return ""


class DiscordHTMLParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.messages = []
        self.cur = None
        self.div_depth = 0
        self.msg_depth = None
        self.in_author = False
        self.in_timestamp = False
        self.in_text = False
        self.text_depth = None
        self.in_embed = False
        self.embed_depth = None
        self.in_reaction_count = False
        self.current_date_divider = ""

    def handle_starttag(self, tag, attrs):
        ad = dict(attrs)
        cls = ad.get("class", "")
        classes = cls.split()
        if tag == "div":
            self.div_depth += 1
            if "date-divider" in classes and ad.get("id", "").startswith("date-"):
                self.current_date_divider = ad["id"].replace("date-", "")

        if tag == "div" and "message" in classes and "data-message-id" in ad:
            self.cur = {
                "id": ad.get("data-message-id", ""),
                "author": "",
                "author_id": "",
                "timestamp": "",
                "date_iso": self.current_date_divider,
                "text": [],
                "embeds": [],
                "attachments": [],
                "reactions": 0,
            }
            self.msg_depth = self.div_depth
            return

        if self.cur is None:
            return

        if tag == "span" and "author" in classes:
            self.in_author = True
            self.cur["author_id"] = ad.get("data-user-id", "")
        elif tag == "span" and "timestamp" in classes:
            self.in_timestamp = True
        elif tag == "div" and "message-text" in classes:
            self.in_text = True
            self.text_depth = self.div_depth
        elif tag == "div" and "embed" in classes:
            self.in_embed = True
            self.embed_depth = self.div_depth
        elif tag == "span" and "reaction-count" in classes:
            self.in_reaction_count = True
        elif tag == "br":
            if self.in_text:
                self.cur["text"].append("\n")
            elif self.in_embed:
                self.cur["embeds"].append("\n")
        elif tag == "img":
            src = ad.get("src", "")
            if src and ("media/" in src or "../media/" in src):
                if src not in self.cur["attachments"]:
                    self.cur["attachments"].append(src)
        elif tag == "a":
            href = ad.get("href", "")
            if href and ("media/" in href or "../media/" in href):
                if href not in self.cur["attachments"]:
                    self.cur["attachments"].append(href)

    def handle_endtag(self, tag):
        if self.cur is not None:
            if tag == "span":
                self.in_author = False
                self.in_timestamp = False
                self.in_reaction_count = False
            elif tag == "div":
                if self.in_text and self.div_depth == self.text_depth:
                    self.in_text = False
                    self.text_depth = None
                if self.in_embed and self.div_depth == self.embed_depth:
                    self.in_embed = False
                    self.embed_depth = None
                if self.div_depth == self.msg_depth:
                    self.cur["text"] = "".join(self.cur["text"]).strip()
                    self.cur["embeds"] = "".join(self.cur["embeds"]).strip()
                    self.cur["author"] = self.cur["author"].strip()
                    self.cur["timestamp"] = self.cur["timestamp"].strip()
                    iso = parse_iso_date(self.cur["timestamp"])
                    if iso:
                        self.cur["date_iso"] = iso
                    self.messages.append(self.cur)
                    self.cur = None
                    self.msg_depth = None
        if tag == "div":
            self.div_depth -= 1

    def handle_data(self, data):
        if self.cur is None:
            return
        if self.in_author:
            self.cur["author"] += data
        elif self.in_timestamp:
            self.cur["timestamp"] += data
        elif self.in_text:
            self.cur["text"].append(data)
        elif self.in_embed:
            self.cur["embeds"].append(data)
        elif self.in_reaction_count:
            try:
                self.cur["reactions"] += int(data.strip())
            except ValueError:
                pass


def parse_html_file(path: Path):
    parser = DiscordHTMLParser()
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        parser.feed(f.read())
    return parser.messages


def build_index(verbose: bool = True):
    if not DISCORD_DIR.exists():
        raise FileNotFoundError(f"Discord export directory not found: {DISCORD_DIR}")

    INDEX_DIR.mkdir(parents=True, exist_ok=True)
    if DB_PATH.exists():
        DB_PATH.unlink()

    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("""
        CREATE TABLE messages (
            id TEXT,
            channel TEXT,
            source_file TEXT,
            author TEXT,
            timestamp TEXT,
            date_iso TEXT,
            text TEXT,
            embeds TEXT,
            attachments TEXT,
            reactions INTEGER
        )
    """)
    c.execute("CREATE INDEX idx_channel_date ON messages(channel, date_iso)")
    c.execute("CREATE INDEX idx_source_file ON messages(source_file)")
    c.execute("""
        CREATE VIRTUAL TABLE messages_fts USING fts5(
            channel, source_file, author, timestamp, text, embeds,
            content='messages', content_rowid='rowid'
        )
    """)

    stats = {}
    channels = sorted(p.name for p in DISCORD_DIR.iterdir() if p.is_dir())

    for channel in channels:
        ch_dir = DISCORD_DIR / channel
        html_files = sorted(ch_dir.glob(f"{channel}-page-*.html"))
        thread_dir = ch_dir / "threads"
        if thread_dir.exists():
            html_files += sorted(thread_dir.glob("*.html"))

        total_msgs = 0
        total_atts = 0
        for hf in html_files:
            rel = hf.relative_to(DISCORD_DIR).as_posix()
            msgs = parse_html_file(hf)
            last_author = ""
            last_date = ""
            for m in msgs:
                # Inherit author/date for consecutive grouped Discord messages
                if m["author"]:
                    last_author = m["author"]
                else:
                    m["author"] = last_author
                if m["date_iso"]:
                    last_date = m["date_iso"]
                else:
                    m["date_iso"] = last_date

                atts = json.dumps(m["attachments"])
                c.execute(
                    "INSERT INTO messages VALUES (?,?,?,?,?,?,?,?,?,?)",
                    (
                        m["id"], channel, rel, m["author"], m["timestamp"],
                        m["date_iso"], m["text"], m["embeds"], atts, m["reactions"],
                    ),
                )
                total_msgs += 1
                total_atts += len(m["attachments"])

        stats[channel] = {
            "files": len(html_files),
            "messages": total_msgs,
            "attachments": total_atts,
        }

    c.execute("INSERT INTO messages_fts(messages_fts) VALUES('rebuild')")
    conn.commit()

    # Export clean plain-text dumps for direct reading
    ann_rows = c.execute(
        "SELECT date_iso, timestamp, author, source_file, text, embeds, attachments, reactions "
        "FROM messages WHERE channel='announcements' ORDER BY rowid ASC"
    ).fetchall()
    with open(INDEX_DIR / "announcements.txt", "w", encoding="utf-8") as f:
        for d, ts, au, sf, tx, em, at, rc in ann_rows:
            if not tx and not em and at == "[]":
                continue
            f.write(f"=== [{ts or d}] {au} ({sf}) [react:{rc}] ===\n")
            if tx:
                f.write(tx + "\n")
            if em:
                f.write("[EMBED] " + em + "\n")
            if at != "[]":
                f.write("[ATTS] " + at + "\n")
            f.write("\n")

    dev_rows = c.execute(
        "SELECT date_iso, timestamp, author, source_file, text, embeds, attachments "
        "FROM messages WHERE channel='dev_log' "
        "AND (source_file LIKE '%2_2_24%' OR source_file LIKE '%2_2_25%' OR source_file LIKE '%2_2_26%') "
        "ORDER BY source_file ASC, rowid ASC"
    ).fetchall()
    with open(INDEX_DIR / "dev_log_recent.txt", "w", encoding="utf-8") as f:
        for d, ts, au, sf, tx, em, at in dev_rows:
            if not tx and not em and at == "[]":
                continue
            f.write(f"=== {sf} | [{ts or d}] {au} ===\n")
            if tx:
                f.write(tx + "\n")
            if em:
                f.write("[EMBED] " + em + "\n")
            if at != "[]":
                f.write("[ATTS] " + at + "\n")
            f.write("\n")

    conn.close()
    if verbose:
        print(f"Built {DB_PATH} ({DB_PATH.stat().st_size:,} bytes)")
        print(json.dumps(stats, indent=2))
    return stats


if __name__ == "__main__":
    build_index(verbose=True)
