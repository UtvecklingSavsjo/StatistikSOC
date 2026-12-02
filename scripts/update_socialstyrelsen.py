"""Import public monthly CSV exports, validate them, then update the static site.

No third-party packages, browser session, API key or login is required.
"""

import argparse
import copy
import csv
from datetime import date
from html.parser import HTMLParser
import http.cookiejar
import io
import json
import os
from pathlib import Path
import re
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = Path("data/socialstyrelsen-monthly.json")
ELDER_URL = "https://sdb.socialstyrelsen.se/if_ald/"
EKB_URL = "https://sdb.socialstyrelsen.se/if_ekb_manad/"
REGIONS = {
    "Jönköpings län": "county", "Aneby": "604", "Gnosjö": "617", "Mullsjö": "642",
    "Habo": "643", "Gislaved": "662", "Vaggeryd": "665", "Jönköping": "680",
    "Nässjö": "682", "Värnamo": "683", "Sävsjö": "684", "Vetlanda": "685",
    "Eksjö": "686", "Tranås": "687",
}
MEASURES = {
    "Antal hushåll": "households", "Utbetalt ekonomiskt bistånd tkr": "paid-excl",
    "Antal barn under 18 år": "children", "Belopp per hushåll kr (belopp/ hushåll)": "amount-household",
    "Belopp per invånare kr (0+ år)": "amount-resident",
}
MONTHS = ["januari", "februari", "mars", "april", "maj", "juni", "juli", "augusti",
          "september", "oktober", "november", "december"]


class Form(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hidden, self.years, self.texts = {}, [], []
        self.action, self.csv_target = None, None
        self.in_years, self.anchor = False, None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "form":
            self.action = a.get("action")
        if tag == "input" and a.get("type") == "hidden" and a.get("name"):
            self.hidden[a["name"]] = a.get("value") or ""
        if tag == "select":
            self.in_years = a.get("id") == "AR"
        if tag == "option" and self.in_years and re.fullmatch(r"\d{4}", a.get("value", "")):
            self.years.append(int(a["value"]))
        if tag == "a":
            match = re.search(r"__doPostBack\('([^']+)',''\)", a.get("href", ""))
            self.anchor = [match[1], ""] if match else None

    def handle_data(self, text):
        self.texts.append(text)
        if self.anchor is not None:
            self.anchor[1] += text

    def handle_endtag(self, tag):
        if tag == "select":
            self.in_years = False
        if tag == "a" and self.anchor is not None:
            if self.anchor[1].strip().lower() == "csv":
                self.csv_target = self.anchor[0]
            self.anchor = None


def parse_source_metadata(html):
    form = Form()
    form.feed(html)
    updated = re.search(r"Senast uppdaterad:\s*(\d{4}-\d{2}-\d{2})", " ".join(form.texts))
    years = sorted(set(form.years), reverse=True)[:2]
    if not years or not updated:
        raise ValueError("Source metadata changed: year selection or update date missing")
    date.fromisoformat(updated[1])
    return years, updated[1]


def selection(items):
    return "".join(f";{item};" for item in items)


def request(opener, url, fields=None):
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, data=urllib.parse.urlencode(fields).encode() if fields is not None else None)
            with opener.open(req, timeout=30) as response:
                raw = response.read(5_000_001)
                if len(raw) > 5_000_000:
                    raise ValueError("Unexpectedly large source response")
                headers = {key.lower(): value for key, value in response.headers.items()}
                try:
                    text = raw.decode("utf-8-sig")
                except UnicodeDecodeError:
                    text = raw.decode("cp1252")
                return text, headers, response.geturl()
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            if attempt == 2:
                raise
            time.sleep(2 ** attempt)


def fetch_csv(base, fields, regions):
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
    opener.addheaders = [("User-Agent", "StatistikSOC monthly statistics import")]
    html, _, _ = request(opener, base + "val.aspx")
    years, updated = parse_source_metadata(html)
    form = Form()
    form.feed(html)
    ids = ["6" if region == "county" else region for region in regions]
    payload = form.hidden | {
        "TYP": "TABELL", "hvOMR": selection(ids), "haOMR": str(len(ids)),
        "hvOMR2": selection(f"i_{region}_{1 if region == '6' else 2}" for region in ids),
        "vAR": selection(years), "vMANAD": selection(range(1, 13)),
        "clientScreenWidth": "1200", "clientScreenHeight": "800", **fields,
    }
    html, _, result_url = request(opener, base + "resultat.aspx", payload)
    result = Form()
    result.feed(html)
    if not result.csv_target or "__VIEWSTATE" not in result.hidden:
        raise ValueError("Source export form changed: CSV export unavailable")
    export_url = urllib.parse.urljoin(result_url, result.action or "resultat.aspx")
    if urllib.parse.urlsplit(export_url).netloc != "sdb.socialstyrelsen.se":
        raise ValueError("Unexpected export destination")
    text, headers, _ = request(opener, export_url, result.hidden | {
        "__EVENTTARGET": result.csv_target, "__EVENTARGUMENT": "",
    })
    if "attachment" not in headers.get("content-disposition", "").lower() or "<html" in text.lower():
        raise ValueError("Source returned a page instead of CSV")
    return text, updated


def fetch_all():
    elder, elder_date = fetch_csv(ELDER_URL, {
        "PERIOD": "1", "vPERIOD": "1", "IND": "2", "vIND": "2", "vIND2": "2",
        "vAGI": ";3;", "vKON": ";3;", "vMATT": ";1;", "vFOR": ";0;",
    }, ["684"])
    regions = list(REGIONS.values())
    households, ekb_date = fetch_csv(EKB_URL, {
        "TABELL": "1", "vTABELL": "1", "vMATT": selection(range(1, 6)),
    }, regions)
    adults, adults_date = fetch_csv(EKB_URL, {
        "TABELL": "2", "vTABELL": "2", "vMATT": ";6;", "vMATT2": "6",
        "vAGI": ";99;", "vKON": ";3;",
    }, regions)
    if ekb_date != adults_date:
        raise ValueError("Source changed during import; retry for a consistent snapshot")
    return (parse_elder_csv(elder), parse_ekb_csv(households), parse_ekb_csv(adults, adults=True),
            {"elderly_care": elder_date, "economic_assistance": ekb_date})


def parse_number(value):
    value = value.strip()
    if value in ("--", "\u00ad\u00ad", "X", ".."):
        return None
    value = value.replace(" ", "").replace("\u00a0", "")
    if not re.fullmatch(r"\d+", value):
        raise ValueError(f"Unexpected source value: {value!r}")
    return int(value)


def csv_rows(text):
    return [[cell.strip() for cell in row] for row in csv.reader(io.StringIO(text), delimiter=";") if row]


def parse_elder_csv(text):
    rows = csv_rows(text)
    title = rows[0][0] if rows else ""
    required = ("Antal, Personer som har beslut om hemtjänst i ordinärt boende", "Sävsjö", "båda könen", "Ålder 65+")
    if not all(item in title for item in required):
        raise ValueError("Unexpected elderly-care selection or unit")
    periods = []
    for label in rows[1]:
        match = re.fullmatch(r"([A-Za-zåäöÅÄÖ]+) (\d{4})", label)
        if not match or match[1].lower() not in MONTHS:
            raise ValueError("Elderly-care month header changed")
        periods.append(f"{match[2]}-{MONTHS.index(match[1].lower()) + 1:02}")
    if len(set(periods)) != len(periods) or len(rows[2]) != len(periods):
        raise ValueError("Duplicate periods or incomplete elderly-care row")
    values = dict(zip(periods, map(parse_number, rows[2])))
    if not any(value is not None for value in values.values()):
        raise ValueError("Empty elderly-care export")
    return values


def parse_ekb_csv(text, adults=False):
    rows = csv_rows(text)
    if not rows or "Ekonomiskt bistånd" not in rows[0][0]:
        raise ValueError("Unexpected economic-assistance export")
    if adults and not all(item in rows[0][0] for item in ("Antal vuxna biståndsmottagare", "Båda könen", "18-65+")):
        raise ValueError("Unexpected adult-recipient selection")
    offset = 1 if adults else 2
    header = ["Region"] if adults else ["Region", "Mått"]
    indices = [i for i, row in enumerate(rows) if row[:offset] == header]
    if len(indices) != 1 or indices[0] == 0:
        raise ValueError("Economic-assistance header changed")
    index = indices[0]
    years, months = rows[index - 1][offset:], rows[index][offset:]
    if len(years) != len(months) or not months:
        raise ValueError("Incomplete year/month header")
    periods = []
    for year, month in zip(years, months):
        if not re.fullmatch(r"\d{4}", year) or month.lower() not in MONTHS:
            raise ValueError("Invalid year/month header")
        periods.append(f"{year}-{MONTHS.index(month.lower()) + 1:02}")
    if len(set(periods)) != len(periods):
        raise ValueError("Duplicate economic-assistance periods")
    expected = {"adult-recipients"} if adults else set(MEASURES.values())
    data = {key: {} for key in expected}
    for row in rows[index + 1:]:
        if len(row) == 1 and row[0].startswith("Socialstyrelsens statistikdatabas"):
            break
        if len(row) != len(periods) + offset or row[0] not in REGIONS:
            raise ValueError("Unknown region or incomplete source row")
        region = REGIONS[row[0]]
        indicator = "adult-recipients" if adults else MEASURES.get(row[1])
        if indicator not in expected or region in data[indicator]:
            raise ValueError("Unknown or duplicated source measure")
        data[indicator][region] = dict(zip(periods, map(parse_number, row[offset:])))
    for values in data.values():
        if set(values) != set(REGIONS.values()):
            raise ValueError("Missing municipalities or county in export")
        if not any(value is not None for series in values.values() for value in series.values()):
            raise ValueError("Empty source measure")
    return data


def extract_constant(html, name):
    match = re.search(r"^    const " + re.escape(name) + r" = (.*);\s*$", html, re.MULTILINE)
    if not match:
        raise ValueError(f"Missing dashboard constant: {name}")
    return json.loads(match[1])


def bootstrap(root):
    html = (root / "index.html").read_text(encoding="utf-8-sig")
    return {"schema_version": 1, "elderly_care": {
        "source_url": ELDER_URL, "source_updated": "2026-09-04",
        "municipality": "684", "data": extract_constant(html, "socialstyrelsenMonthlyData"),
    }, "economic_assistance": extract_constant(html, "sosEkbMonthlyData")}


def latest_period(data):
    periods = [period for series in data.values() for period, value in series.items() if value is not None]
    if not periods:
        raise ValueError("No published monthly values")
    return max(periods)


def merge_snapshot(previous, elder, households, adults, source_dates, checked_at):
    result = copy.deepcopy(previous)
    if result.get("schema_version") != 1:
        raise ValueError("Unsupported snapshot schema")
    date.fromisoformat(checked_at)
    old_elder = {f"{year}-{int(month):02}": value for year, months in result["elderly_care"]["data"].items() for month, value in months.items()}
    if latest_period({"684": elder}) < latest_period({"684": old_elder}):
        raise ValueError("Elderly-care export unexpectedly rolled back")
    if latest_period(households["paid-excl"]) < latest_period(result["economic_assistance"]["data"]["paid-excl"]):
        raise ValueError("Economic-assistance export unexpectedly rolled back")
    for key, old_date in (("elderly_care", result["elderly_care"].get("source_updated", "")),
                          ("economic_assistance", result["economic_assistance"].get("updated", ""))):
        date.fromisoformat(source_dates[key])
        if source_dates[key] < old_date:
            raise ValueError("Source update date unexpectedly rolled back")
    for period, value in elder.items():
        year, month = period.split("-")
        result["elderly_care"]["data"].setdefault(year, {})[str(int(month))] = value
    result["elderly_care"].update(source_updated=source_dates["elderly_care"], latest_period=latest_period({"684": elder}))
    # Derive recipients only where both components are actually published.
    imported = copy.deepcopy(households) | copy.deepcopy(adults)
    imported["recipients"] = {}
    for region, series in imported["children"].items():
        adult_series = imported["adult-recipients"][region]
        if set(series) != set(adult_series):
            raise ValueError("Adult and child periods differ")
        imported["recipients"][region] = {period: value + adult_series[period]
            if value is not None and adult_series[period] is not None else None for period, value in series.items()}
    ekb = result["economic_assistance"]
    for indicator, regions in imported.items():
        for region, series in regions.items():
            ekb["data"].setdefault(indicator, {}).setdefault(region, {}).update(series)
    periods = sorted({period for regions in ekb["data"].values() for series in regions.values() for period in series})
    published = sorted({period for regions in ekb["data"].values() for series in regions.values() for period, value in series.items() if value is not None})
    ekb.update(months=periods, updated=source_dates["economic_assistance"], checked=checked_at,
               latest_period=published[-1], periodText=f"månadsuppgifter {period_label(published[0])}–{period_label(published[-1])}")
    result["checked_at"] = checked_at
    return result


def period_label(period):
    year, month = period.split("-")
    return f"{MONTHS[int(month) - 1]} {year}"


def render_html(html, snapshot):
    for name, value in (("socialstyrelsenMonthlyData", snapshot["elderly_care"]["data"]),
                        ("sosEkbMonthlyData", snapshot["economic_assistance"])):
        html, count = re.subn(r"(^    const " + name + r" = ).*(;\s*$)",
                             lambda match: match[1] + json.dumps(value, ensure_ascii=False, separators=(",", ":"), sort_keys=True) + ";",
                             html, count=1, flags=re.MULTILINE)
        if count != 1:
            raise ValueError(f"Dashboard format changed: {name}")
    elder = snapshot["elderly_care"]
    ekb = snapshot["economic_assistance"]
    notes = {
        "socialstyrelsen-monthly-note": f'Socialstyrelsens månadsstatistik för Sävsjö, 65+ år, båda könen. Uppgifter till och med {period_label(elder["latest_period"])}. Källan uppdaterad {elder["source_updated"]}. Automatisk hämtning senast kontrollerad {snapshot["checked_at"]}. <a href="{ELDER_URL}">Öppna källan</a>.',
        "sos-ekb-source-note": f'Källa: Socialstyrelsens statistikdatabas för ekonomiskt bistånd. Månadsuppgifterna följer vald huvudkommun. {ekb["periodText"].capitalize()}. Källan uppdaterad {ekb["updated"]}. Automatisk hämtning senast kontrollerad {snapshot["checked_at"]}. <a href="{EKB_URL}val.aspx">Öppna källan</a>. Årsjämförelsen nedan avser 2025.',
    }
    for identifier, text in notes.items():
        html, count = re.subn(r'(<div[^>]*\bid="' + identifier + r'"[^>]*>).*?(</div>)',
                             lambda match: match[1] + text + match[2], html, count=1, flags=re.DOTALL)
        if count != 1:
            raise ValueError(f"Dashboard source note missing: {identifier}")
    return html


def atomic_write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = None
    try:
        with tempfile.NamedTemporaryFile(mode="w", encoding="utf-8", newline="\n", dir=path.parent, delete=False) as handle:
            temporary = Path(handle.name)
            handle.write(text)
        os.replace(temporary, path)
    finally:
        if temporary is not None and temporary.exists():
            temporary.unlink()


def update(root=ROOT, fetcher=fetch_all, checked_at=None):
    root = Path(root)
    path = root / DATA_FILE
    previous = json.loads(path.read_text(encoding="utf-8")) if path.exists() else bootstrap(root)
    # All network operations and validation finish before writing any file.
    snapshot = merge_snapshot(previous, *fetcher(), checked_at or date.today().isoformat())
    html = (root / "index.html").read_text(encoding="utf-8-sig")
    outputs = {path: json.dumps(snapshot, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
               root / "index.html": render_html(html, snapshot)}
    changed = []
    for destination, content in outputs.items():
        if not destination.exists() or destination.read_text(encoding="utf-8") != content:
            atomic_write(destination, content)
            changed.append(str(destination.relative_to(root)))
    print(json.dumps({"changed": changed, "checked_at": snapshot["checked_at"],
                      "elder_latest": snapshot["elderly_care"]["latest_period"],
                      "ekb_latest": snapshot["economic_assistance"]["latest_period"]}, ensure_ascii=False))
    return changed


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Validate saved snapshot and HTML without accessing the network")
    args = parser.parse_args()
    if args.check:
        data = json.loads((ROOT / DATA_FILE).read_text(encoding="utf-8"))
        html = (ROOT / "index.html").read_text(encoding="utf-8-sig")
        if render_html(html, data) != html:
            raise ValueError("Dashboard differs from saved source snapshot")
        print("Saved monthly data and dashboard are consistent")
    else:
        update()


if __name__ == "__main__":
    main()
