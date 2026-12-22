#!/usr/bin/env python3
"""Validate external links in markdown files are reachable.

Used to keep references/curated-references.md honest — every cited link must be
reachable, otherwise it is removed or replaced. The agent should run this before
publishing or before citing a reference in work output.

Usage:
    python scripts/validate_links.py references/curated-references.md
    python scripts/validate_links.py *.md --timeout 10
"""

import argparse
import re
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

try:
    import requests
except ImportError as exc:
    print(f"Missing dependency: {exc.name}. Install with: pip install requests", file=sys.stderr)
    sys.exit(1)

LINK_RE = re.compile(r"\[([^\]]*)\]\((https?://[^)]+)\)")


def check_link(url, timeout):
    try:
        resp = requests.head(url, timeout=timeout, allow_redirects=True,
                             headers={"User-Agent": "UniDesign-agent/1.0"})
        if resp.status_code >= 400:
            resp = requests.get(url, timeout=timeout, allow_redirects=True,
                                headers={"User-Agent": "UniDesign-agent/1.0"})
        return url, resp.status_code < 400, resp.status_code
    except requests.RequestException:
        return url, False, None


def extract_links(text):
    return [(m.group(1), m.group(2)) for m in LINK_RE.finditer(text)]


def main():
    parser = argparse.ArgumentParser(description="Validate external links in markdown files.")
    parser.add_argument("files", nargs="+", help="Markdown files to check")
    parser.add_argument("--timeout", type=int, default=10, help="Request timeout in seconds")
    args = parser.parse_args()

    all_links = []
    for path in args.files:
        p = Path(path)
        if not p.exists():
            print(f"File not found: {path}", file=sys.stderr)
            continue
        text = p.read_text(encoding="utf-8")
        for label, url in extract_links(text):
            all_links.append((path, label, url))

    if not all_links:
        print("No external links found.")
        return 0

    failures = []
    checked = 0
    with ThreadPoolExecutor(max_workers=8) as pool:
        futures = {pool.submit(check_link, url, args.timeout): (path, label, url)
                   for path, label, url in all_links}
        for future in as_completed(futures):
            path, label, url = futures[future]
            url, ok, status = future.result()
            checked += 1
            status_str = str(status) if status is not None else "ERR"
            if not ok:
                failures.append((path, label, url, status_str))
                print(f"FAIL [{status_str}] {url}  (in {path})")
            else:
                print(f"ok   [{status_str}] {url}")

    print(f"\nChecked {checked} link(s). {len(failures)} failed.")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
