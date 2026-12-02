import copy
import json
from pathlib import Path
import tempfile
import unittest

from scripts import update_socialstyrelsen as sync

FIXTURES = Path(__file__).parent / "fixtures"


def fixture(name):
    return (FIXTURES / name).read_text(encoding="utf-8-sig")


def previous():
    # Frozen baseline: tests must not depend on next month's production snapshot.
    return {"schema_version": 1, "elderly_care": {
        "source_url": sync.ELDER_URL, "source_updated": "2026-09-04", "municipality": "684",
        "data": {"2025": {"12": 357}, "2026": {"1": 365}},
    }, "economic_assistance": {"source": "Socialstyrelsen", "sourceUrl": sync.EKB_URL + "val.aspx",
        "updated": "2026-08-31", "months": ["2025-12", "2026-01"],
        "data": {"paid-excl": {"684": {"2025-12": 1341, "2026-01": 1406}}}}}


class ImportTests(unittest.TestCase):
    def test_real_elder_export_preserves_dates_and_selection(self):
        points = sync.parse_elder_csv(fixture("elder.csv"))
        self.assertEqual(points["2026-07"], 359)
        self.assertEqual(points["2026-09"], 358)
        self.assertEqual(len(points), 9)
        with self.assertRaises(ValueError):
            sync.parse_elder_csv(fixture("elder.csv").replace("65+", "80+"))

    def test_bulk_export_uses_year_and_region_headers_not_row_order(self):
        data = sync.parse_ekb_csv(fixture("ekb.csv"))
        self.assertEqual(data["paid-excl"]["684"]["2026-10"], 1111)
        self.assertEqual(data["households"]["686"]["2026-10"], 210)
        self.assertIsNone(data["households"]["684"]["2026-11"])
        self.assertEqual(len(data["households"]), 14)
        adults = sync.parse_ekb_csv(fixture("ekb-adults.csv"), adults=True)
        self.assertEqual(adults["adult-recipients"]["684"]["2026-10"], 141)

    def test_rollover_is_read_from_source_without_fixed_year(self):
        changed = fixture("ekb.csv").replace("2026", "2027").replace("2025", "2026")
        self.assertEqual(sync.parse_ekb_csv(changed)["paid-excl"]["684"]["2027-10"], 1111)
        meta = '<select id="AR"><option value="2027">2027</option><option value="2026">2026</option></select><b>Senast uppdaterad:</b> <b>2027-02-28</b>'
        self.assertEqual(sync.parse_source_metadata(meta), ([2027, 2026], "2027-02-28"))

    def test_zero_missing_and_confidential_are_distinct(self):
        self.assertEqual(sync.parse_number("0"), 0)
        self.assertEqual(sync.parse_number("1\u00a0111"), 1111)
        for value in ("--", "\u00ad\u00ad", "X", ".."):
            self.assertIsNone(sync.parse_number(value))
        for value in ("", "NaN", "-1", "12 cats"):
            with self.assertRaises(ValueError):
                sync.parse_number(value)

    def test_changed_or_incomplete_export_fails_closed(self):
        with self.assertRaises(ValueError):
            sync.parse_ekb_csv(fixture("ekb.csv").replace("Antal hushåll", "Nytt mått"))
        truncated = "\n".join(line for line in fixture("ekb.csv").splitlines() if not line.startswith("Eksjö;"))
        with self.assertRaises(ValueError):
            sync.parse_ekb_csv(truncated)

    def test_merge_preserves_history_accepts_revisions_and_derives_recipients(self):
        baseline = previous()
        baseline["elderly_care"]["data"]["2024"] = {"12": 300}
        result = sync.merge_snapshot(baseline, sync.parse_elder_csv(fixture("elder.csv")),
            sync.parse_ekb_csv(fixture("ekb.csv")),
            sync.parse_ekb_csv(fixture("ekb-adults.csv"), adults=True),
            {"elderly_care": "2026-11-04", "economic_assistance": "2026-11-30"}, "2026-12-02")
        self.assertEqual(result["elderly_care"]["data"]["2024"]["12"], 300)
        self.assertEqual(result["elderly_care"]["latest_period"], "2026-09")
        self.assertEqual(result["economic_assistance"]["data"]["recipients"]["684"]["2026-10"], 185)
        self.assertIsNone(result["economic_assistance"]["data"]["recipients"]["684"]["2026-11"])
        revised = sync.parse_elder_csv(fixture("elder.csv"))
        revised["2026-01"] = 366
        again = sync.merge_snapshot(result, revised, sync.parse_ekb_csv(fixture("ekb.csv")),
            sync.parse_ekb_csv(fixture("ekb-adults.csv"), adults=True),
            {"elderly_care": "2026-11-04", "economic_assistance": "2026-11-30"}, "2026-12-02")
        self.assertEqual(again["elderly_care"]["data"]["2026"]["1"], 366)
        with self.assertRaises(ValueError):
            sync.merge_snapshot(result, {"2026-01": 365}, sync.parse_ekb_csv(fixture("ekb.csv")),
                sync.parse_ekb_csv(fixture("ekb-adults.csv"), adults=True),
                {"elderly_care": "2026-11-04", "economic_assistance": "2026-11-30"}, "2026-12-02")

    def test_fetch_failure_never_changes_existing_files(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for name in ("index.html", "dashboard_index.html"):
                (root / name).write_bytes((Path(__file__).parents[1] / name).read_bytes())
            before = {name: (root / name).read_bytes() for name in ("index.html", "dashboard_index.html")}
            def unavailable():
                raise ValueError("Socialstyrelsen unavailable")
            with self.assertRaises(ValueError):
                sync.update(root, fetcher=unavailable)
            for name, value in before.items():
                self.assertEqual((root / name).read_bytes(), value)
            self.assertFalse((root / "data/socialstyrelsen-monthly.json").exists())

    def test_html_generation_updates_monthly_data_and_is_idempotent(self):
        root = Path(__file__).parents[1]
        data = sync.merge_snapshot(previous(), sync.parse_elder_csv(fixture("elder.csv")),
            sync.parse_ekb_csv(fixture("ekb.csv")),
            sync.parse_ekb_csv(fixture("ekb-adults.csv"), adults=True),
            {"elderly_care": "2026-11-04", "economic_assistance": "2026-11-30"}, "2026-12-02")
        for name in ("index.html",):
            html = sync.render_html((root / name).read_text(encoding="utf-8-sig"), data)
            self.assertIn("2026-12-02", html)
            self.assertIn("september 2026", html)
            self.assertEqual(sync.extract_constant(html, "socialstyrelsenMonthlyData"), data["elderly_care"]["data"])
            self.assertEqual(sync.extract_constant(html, "sosEkbMonthlyData"), data["economic_assistance"])
            self.assertEqual(sync.render_html(html, data), html)
            if name == "index.html":
                self.assertIn("oktober 2026", html)


if __name__ == "__main__":
    unittest.main()
