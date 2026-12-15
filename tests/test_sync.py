import unittest

from scripts.sync_readme import (
    START_MARKER, END_MARKER, build_table, parse_rows, replace_table
)

HEADER = "日期,分类,项目名,链接,一句话亮点,可复用启发\n"
ROW = "2026/2/3,设计,Sketch,https://example.org,亮点,启发\n"


class SyncTests(unittest.TestCase):
    def test_newest_by_url_even_if_sheet_is_unsorted(self):
        newer = ROW.replace("2026/2/3", "2026-10-04")
        data = parse_rows(HEADER + newer + ROW + newer.replace("Sketch", "Updated"))
        self.assertEqual([(r["date"], r["title"]) for r in data], [("2026-10-04", "Updated")])

    def test_reordered_fields_and_optional_cover(self):
        data = parse_rows('\ufeff分类,名称,日期,链接,封面图,亮点,启发\r\n工艺,"纸,墨",2026年1月9日,,,书,"两\n行"')
        self.assertEqual(data[0]["date"], "2026-01-09")
        self.assertEqual(data[0]["takeaway"], "两\n行")
        self.assertEqual(data[0]["title"], "纸,墨")

    def test_invalid_responses_never_replace_the_table(self):
        for bad in ["<html>Sign in</html>", "one,two", HEADER + "truncated,row",
                    HEADER + ROW.replace("https:", "file:"), HEADER]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                build_table(parse_rows(bad))

    def test_table_escaping_and_day_limit(self):
        items = parse_rows(HEADER + ROW.replace("Sketch", '"A | B]\n<box>"').replace(".org", ".org/(1)"))
        table = build_table(items)
        self.assertIn("A \\| B\\] &lt;box&gt;", table)
        self.assertIn("%281%29", table)
        self.assertEqual(len(table.splitlines()), 3)
        rows = [dict(items[0], date=f"2026-03-{i:02}") for i in range(1, 17)]
        self.assertEqual(len(build_table(rows).splitlines()), 16)

    def test_idempotent_and_scoped_to_markers(self):
        items = parse_rows(HEADER + ROW)
        template = "before" + START_MARKER + "old" + END_MARKER + "after"
        output = replace_table(template, items)
        self.assertTrue(output.startswith("before" + START_MARKER))
        self.assertTrue(output.endswith(END_MARKER + "after"))
        self.assertEqual(replace_table(output, items), output)
        for broken in [END_MARKER + START_MARKER, template * 2, "missing"]:
            with self.assertRaises(ValueError):
                replace_table(broken, items)

    def test_repository_default_feed_in_sync(self):
        from scripts.sync_readme import CSV_URL, README_PATH
        page = (README_PATH.parent / "index.html").read_text(encoding="utf-8")
        self.assertIn(CSV_URL, page)
        self.assertEqual(README_PATH.read_text(encoding="utf-8").count(START_MARKER), 1)

