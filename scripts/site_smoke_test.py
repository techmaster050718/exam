import argparse
import json
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urljoin
from urllib.request import urlopen


ROOT = Path(__file__).resolve().parents[1]


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.local_links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        for key in ("href", "src"):
            value = attrs.get(key)
            if value and not value.startswith(("http://", "https://", "mailto:", "tel:", "data:", "#")):
                self.local_links.append(value)


def read_url(base_url, path):
    url = urljoin(base_url.rstrip("/") + "/", path)
    with urlopen(url, timeout=10) as response:
        return response.status, response.read()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", default="http://127.0.0.1:4173")
    args = parser.parse_args()

    subjects_path = ROOT / "data" / "subjects.json"
    subjects = json.loads(subjects_path.read_text(encoding="utf-8"))

    pages = {
        "index.html",
        "vocabulary-arsenal.html",
        "idiom-arsenal.html",
        "professional-interview-arsenal.html",
        "geography.html",
        "study-fear.html",
        "revision.html",
        "subject.html",
        "test.html",
        "result.html",
        "download-result.html",
        "performance-overview.html",
        "ssb.html",
    }
    for subject in subjects:
        href = subject.get("href")
        if href:
            pages.add(href.split("?", 1)[0])

    failures = []
    passed = []

    for page in sorted(pages):
        if not (ROOT / page).exists():
            failures.append((page, "404_LOCAL_FILE"))
            continue
        try:
            status, body = read_url(args.base_url, page)
            text = body.decode("utf-8", "replace")
            if status != 200:
                failures.append((page, f"HTTP_{status}"))
                continue
            if "Could not load" in text:
                failures.append((page, "VISIBLE_LOADING_ERROR_MARKUP"))
                continue

            parser = LinkParser()
            parser.feed(text)
            missing = []
            for linked in parser.local_links:
                clean = linked.split("?", 1)[0]
                if not clean:
                    continue
                if clean.startswith("/") or clean.startswith("javascript:"):
                    continue
                local_path = (ROOT / clean).resolve()
                try:
                    local_path.relative_to(ROOT.resolve())
                except ValueError:
                    continue
                if not local_path.exists():
                    missing.append(clean)
            if missing:
                failures.append((page, "MISSING_LINKS:" + ",".join(sorted(set(missing)))))
                continue
            passed.append(page)
        except (HTTPError, URLError, TimeoutError) as error:
            failures.append((page, str(error)))

    json_failures = []
    json_passed = []
    for data_file in sorted((ROOT / "data").glob("*.json")):
        try:
            json.loads(data_file.read_text(encoding="utf-8"))
            json_passed.append(data_file.name)
        except json.JSONDecodeError as error:
            json_failures.append((data_file.name, str(error)))

    print("SITE_SMOKE_TEST")
    print(f"Pages passed: {len(passed)}")
    print(f"Pages failed: {len(failures)}")
    for page in passed:
        print(f"PASS {page}")
    for page, reason in failures:
        print(f"FAIL {page}: {reason}")
    print(f"JSON valid: {len(json_passed)}")
    print(f"JSON invalid: {len(json_failures)}")
    for name, reason in json_failures:
        print(f"FAIL JSON {name}: {reason}")

    return 1 if failures or json_failures else 0


if __name__ == "__main__":
    sys.exit(main())
