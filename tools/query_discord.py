#!/usr/bin/env python3
"""
Fast CLI search tool for the Nucleares Discord archives (index/discord_index.db).
Automatically builds the SQLite FTS5 index on first run if missing.

Examples:
  python tools/query_discord.py search "steam jet ejector" --since 2026-11-25
  python tools/query_discord.py search "xenon OR iodine" --channel dev_log
  python tools/query_discord.py search "pressurizer" --helpers-only --limit 15
  python tools/query_discord.py context "help_and_questions/help_and_questions-page-5.html" 18345 --window 8
  python tools/query_discord.py devlog --since 2026-11-25
  python tools/query_discord.py images "chemical" --limit 10
"""

import argparse
import json
import sqlite3
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DISCORD_DIR = REPO_ROOT / "discord_channels"
DB_PATH = REPO_ROOT / "index" / "discord_index.db"

TRUSTED_HELPERS = (
    "nucleares",
    "samthewreck",
    "golden_aura",
    "finnfurwolf",
    "corvuscorax1855",
    "dazzed4589",
    "kerballone",
    "faurana",
    "nightmare.night",
    "leoofeve",
    "kizukuru",
    "cras",
    "krut888",
)


def ensure_index():
    if not DB_PATH.exists():
        print("Index not found; building index/discord_index.db from discord_channels/ ...", file=sys.stderr)
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import build_index
        build_index.build_index(verbose=True)


def cmd_search(args):
    ensure_index()
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()

    sql = """
        SELECT m.rowid, m.date_iso, m.timestamp, m.author, m.channel, m.source_file,
               m.text, m.embeds, m.attachments, m.reactions
        FROM messages_fts f
        JOIN messages m ON f.rowid = m.rowid
        WHERE messages_fts MATCH ?
    """
    params = [args.query]

    if args.channel and args.channel != "all":
        sql += " AND m.channel = ?"
        params.append(args.channel)
    if args.since:
        sql += " AND m.date_iso >= ?"
        params.append(args.since)
    if args.until:
        sql += " AND m.date_iso <= ?"
        params.append(args.until)
    if args.author:
        sql += " AND lower(m.author) = ?"
        params.append(args.author.lower())
    if args.helpers_only:
        ph = ",".join("?" * len(TRUSTED_HELPERS))
        sql += f" AND lower(m.author) IN ({ph})"
        params.extend(TRUSTED_HELPERS)
    if args.with_images:
        sql += " AND m.attachments != '[]'"

    if args.sort == "recent":
        sql += " ORDER BY m.date_iso DESC, m.rowid ASC LIMIT ?"
    else:
        ph = ",".join("?" * len(TRUSTED_HELPERS))
        sql += f"""
            ORDER BY
                CASE WHEN lower(m.author) = 'nucleares' THEN 0
                     WHEN lower(m.author) IN ({ph}) THEN 1
                     ELSE 2 END,
                m.date_iso DESC,
                m.reactions DESC
            LIMIT ?
        """
        params.extend(TRUSTED_HELPERS)
    params.append(args.limit)

    rows = c.execute(sql, params).fetchall()
    conn.close()

    print(f"=== Found {len(rows)} results for {args.query!r} ===")
    for rid, d, ts, au, ch, sf, tx, em, at, rc in rows:
        print(f"#{rid} [{ts or d}] {au} ({ch} | {sf}) [react:{rc}]")
        if tx:
            print("  " + tx.replace("\n", "\n  ")[:800])
        if em:
            print("  [EMBED] " + em.replace("\n", "\n  ")[:350])
        if at != "[]":
            atts = [resolve_att_path(ch, a) for a in json.loads(at)]
            print("  [FILES] " + ", ".join(atts))
        print()


def resolve_att_path(channel: str, raw_src: str) -> str:
    clean = raw_src.replace("../", "")
    return f"discord_channels/{channel}/{clean}"


def cmd_context(args):
    ensure_index()
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    sf = args.source_file.replace("\\", "/")
    rows = c.execute(
        "SELECT rowid, date_iso, timestamp, author, channel, text, attachments "
        "FROM messages WHERE source_file = ? AND rowid BETWEEN ? AND ? ORDER BY rowid DESC",
        (sf, args.rowid - args.window, args.rowid + args.window),
    ).fetchall()
    conn.close()

    print(f"=== Context in {sf} around #{args.rowid} (±{args.window}) ===")
    for rid, d, ts, au, ch, tx, at in rows:
        mark = ">>>" if rid == args.rowid else "   "
        print(f"{mark} #{rid} [{ts or d}] {au}: {tx}")
        if at != "[]":
            atts = [resolve_att_path(ch, a) for a in json.loads(at)]
            print("      [FILES] " + ", ".join(atts))


def cmd_devlog(args):
    ensure_index()
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    sql = (
        "SELECT date_iso, timestamp, author, source_file, text "
        "FROM messages WHERE channel='dev_log' AND source_file LIKE '%threads%'"
    )
    params = []
    if args.since:
        sql += " AND date_iso >= ?"
        params.append(args.since)
    sql += " ORDER BY date_iso DESC, source_file DESC, rowid ASC LIMIT ?"
    params.append(args.limit)
    rows = c.execute(sql, params).fetchall()
    conn.close()
    for d, ts, au, sf, tx in rows:
        if not tx.strip():
            continue
        print(f"=== [{ts or d}] {sf} ({au}) ===")
        print(tx)
        print()


def cmd_images(args):
    args.with_images = True
    args.helpers_only = False
    args.author = None
    cmd_search(args)


def main():
    p = argparse.ArgumentParser(description="Search indexed Nucleares Discord channels.")
    sub = p.add_subparsers(dest="cmd", required=True)

    sp = sub.add_parser("search", help="Full-text search across Discord messages")
    sp.add_argument("query", help="FTS5 query (e.g. '\"retention tank\"', 'xenon AND boron')")
    sp.add_argument("--channel", default="all", choices=["all", "help_and_questions", "dev_log", "announcements"])
    sp.add_argument("--since", help="Filter messages on or after YYYY-MM-DD (e.g. 2026-11-25 for post-V2.2.25.222)")
    sp.add_argument("--until", help="Filter messages on or before YYYY-MM-DD")
    sp.add_argument("--author", help="Filter by exact Discord author username")
    sp.add_argument("--helpers-only", action="store_true", help="Restrict to developer + trusted community helpers")
    sp.add_argument("--with-images", action="store_true", help="Only return messages with attachments")
    sp.add_argument("--sort", default="authority", choices=["authority", "recent"])
    sp.add_argument("--limit", type=int, default=20)
    sp.set_defaults(func=cmd_search)

    cp = sub.add_parser("context", help="Show surrounding conversation messages around a rowid")
    cp.add_argument("source_file", help="Relative source_file from search results")
    cp.add_argument("rowid", type=int, help="Message rowid (#number from search results)")
    cp.add_argument("--window", type=int, default=8)
    cp.set_defaults(func=cmd_context)

    dp = sub.add_parser("devlog", help="List recent patch note threads")
    dp.add_argument("--since", default="2026-11-01", help="YYYY-MM-DD cutoff (default: 2026-11-01)")
    dp.add_argument("--limit", type=int, default=25)
    dp.set_defaults(func=cmd_devlog)

    ip = sub.add_parser("images", help="Search messages with image attachments")
    ip.add_argument("query", help="FTS5 query")
    ip.add_argument("--channel", default="help_and_questions")
    ip.add_argument("--since", help="YYYY-MM-DD cutoff")
    ip.add_argument("--until", help="YYYY-MM-DD cutoff")
    ip.add_argument("--sort", default="recent", choices=["authority", "recent"])
    ip.add_argument("--limit", type=int, default=15)
    ip.set_defaults(func=cmd_images)

    args = p.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
