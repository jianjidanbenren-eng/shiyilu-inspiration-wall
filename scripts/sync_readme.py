#!/usr/bin/env python3
"""Sync the '最近更新' table in README.md from the public Google Sheet CSV."""

import csv
import io
import pathlib
import re
import urllib.request
from collections import OrderedDict

CSV_URL = (
    "https://docs.google.com/spreadsheets/d/"
    "1UTyOax-PXlEMWOb2vPI5wsPgSPchDcqwWyFd2SoRiC0/export?format=csv&gid=0"
)
README_PATH = pathlib.Path(__file__).resolve().parent.parent / "README.md"
START_MARKER = "<!-- RECENT_UPDATES_START -->"
END_MARKER = "<!-- RECENT_UPDATES_END -->"
MAX_DAYS = 14


def fetch_rows():
    req = urllib.request.Request(
        CSV_URL,
        headers={
            "User-Agent": (
                "Mozilla/5.0 (compatible; Google-Agent; "
                "+https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)"
            )
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        text = resp.read().decode("utf-8-sig")
    rows = list(csv.reader(io.StringIO(text)))
    if len(rows) <= 1:
        return []
    items = []
    for row in rows[1:]:
        if len(row) < 4:
            continue
        date, category, title, url = (c.strip() for c in row[:4])
        if not date or not title:
            continue
        items.append({"date": date, "category": category, "title": title, "url": url})
    return items


def build_table(items):
    grouped = OrderedDict()
    for it in reversed(items):
        grouped.setdefault(it["date"], []).append(it)

    sorted_dates = sorted(grouped.keys(), reverse=True)[:MAX_DAYS]
    lines = [
        "| 日期 | 同步收录内容 |",
        "| ----- | ----- |",
    ]
    for d in sorted_dates:
        day_items = grouped[d]
        links = []
        for it in day_items:
            safe_title = it["title"].replace("|", "\\|")
            if it["url"].startswith(("http://", "https://")):
                links.append(f"[{safe_title}]({it['url']})")
            else:
                links.append(f"`{safe_title}`")
        cats = " / ".join(dict.fromkeys(it["category"] for it in day_items if it["category"]))
        summary = f"收录 {len(day_items)} 条（{cats}）：" + "、".join(links)
        lines.append(f"| {d} | {summary} |")
    return "\n".join(lines)


def main():
    items = fetch_rows()
    if not items:
        print("No rows fetched; skipping README update.")
        return

    readme = README_PATH.read_text(encoding="utf-8")
    pattern = re.compile(
        re.escape(START_MARKER) + r".*?" + re.escape(END_MARKER),
        re.DOTALL,
    )
    if not pattern.search(readme):
        raise RuntimeError("Sync markers not found in README.md")

    table_md = build_table(items)
    replacement = f"{START_MARKER}\n{table_md}\n{END_MARKER}"
    updated = pattern.sub(replacement, readme, count=1)

    if updated != readme:
        README_PATH.write_text(updated, encoding="utf-8")
        print(f"Updated README.md with {len(items)} items.")
    else:
        print("README.md is already up to date.")


if __name__ == "__main__":
    main()
