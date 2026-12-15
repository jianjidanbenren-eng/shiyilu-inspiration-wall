#!/usr/bin/env python3
"""Refresh only the marked README table, using the wall's column and identity rules."""

import csv
import html
import io
import pathlib
import re
import urllib.request
from urllib.parse import quote, urlsplit

CSV_URL = (
    "https://docs.google.com/spreadsheets/d/"
    "1UTyOax-PXlEMWOb2vPI5wsPgSPchDcqwWyFd2SoRiC0/export?format=csv&gid=0"
)
README_PATH = pathlib.Path(__file__).resolve().parent.parent / "README.md"
START_MARKER = "<!-- RECENT_UPDATES_START -->"
END_MARKER = "<!-- RECENT_UPDATES_END -->"
MAX_DAYS = 14
HEADERS = {
    "date": ("日期", "date", "Date"),
    "category": ("分类", "category", "Category"),
    "title": ("项目名", "title", "Title", "名称"),
    "url": ("链接", "url", "URL"),
    "summary": ("一句话亮点", "亮点", "summary", "Summary"),
    "takeaway": ("可复用启发", "启发", "takeaway", "Takeaway"),
}


def parse_rows(text):
    rows = csv.reader(io.StringIO(text.lstrip("\ufeff"), newline=""), strict=True)
    rows = ([cell.strip() for cell in row] for row in rows if any(c.strip() for c in row))
    header = next(rows, [])
    fields = {}
    for key, names in HEADERS.items():
        column = next((header.index(n) for n in names if n in header), None)
        if column is None:
            raise ValueError(f"Missing column: {key}")
        fields[key] = column

    records = {}
    for row in rows:
        if len(row) <= max(fields.values()):
            raise ValueError("Incomplete spreadsheet record")
        entry = {k: row[i] for k, i in fields.items()}
        if not entry["title"]:
            continue
        date = re.fullmatch(r"([0-9]{4})[-/.年]([0-9]{1,2})[-/.月]([0-9]{1,2})日?", entry["date"])
        if date:
            entry["date"] = "-".join(x.zfill(2) for x in date.groups())
        entry["category"] = entry["category"] or "灵感"
        url = entry["url"]
        if url:
            parsed = urlsplit(url)
            if parsed.scheme not in ("http", "https") or not parsed.hostname or parsed.username or parsed.password:
                raise ValueError("Invalid project URL")
        key = url or (entry["date"], entry["title"])
        if key not in records or entry["date"] >= records[key]["date"]:
            records[key] = entry
    return list(records.values())


def fetch_rows():
    request = urllib.request.Request(CSV_URL, headers={"User-Agent": "Shiyilu-README-Sync/1.0"})
    with urllib.request.urlopen(request, timeout=20) as response:
        return parse_rows(response.read().decode("utf-8-sig"))


def label(value):
    plain = html.escape(" ".join(value.splitlines()), quote=False)
    return re.sub(r"([\\|*_\x60\[\]~])", lambda m: "\\" + m[0], plain)


def build_table(items):
    days = {}
    for item in items:
        if item["date"]:
            days.setdefault(item["date"], []).append(item)
    if not days:
        raise ValueError("No dated records; keeping the previous table")
    lines = ["| 日期 | 同步收录内容 |", "| ----- | ----- |"]
    for day in sorted(days, reverse=True)[:MAX_DAYS]:
        entries = days[day]
        links = []
        for item in entries:
            title = label(item["title"])
            url = quote(item["url"], safe=":/?&%#=+;,@!$'*-._~")
            links.append(f"[{title}]({url})" if url else title)
        categories = " / ".join(dict.fromkeys(label(it["category"]) for it in entries))
        lines.append(f"| {label(day)} | 收录 {len(entries)} 条（{categories}）：{'、'.join(links)} |")
    return "\n".join(lines)


def replace_table(readme, items):
    if readme.count(START_MARKER) != 1 or readme.count(END_MARKER) != 1:
        raise ValueError("Expected exactly one pair of README sync markers")
    before, _, tail = readme.partition(START_MARKER)
    _, end, after = tail.partition(END_MARKER)
    if not end:
        raise ValueError("README sync markers out of order")
    return f"{before}{START_MARKER}\n{build_table(items)}\n{END_MARKER}{after}"


def main():
    items = fetch_rows()
    readme = README_PATH.read_text(encoding="utf-8")
    updated = replace_table(readme, items)
    if updated != readme:
        README_PATH.write_text(updated, encoding="utf-8")
        print(f"Updated README from {len(items)} projects.")
    else:
        print("README is up to date.")


if __name__ == "__main__":
    main()
