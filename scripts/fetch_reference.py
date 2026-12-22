#!/usr/bin/env python3
"""Fetch a reference website and extract design-relevant information.

Helps the agent extract patterns (colors, typography hints, layout structure)
from a live reference URL without browsing it manually. Outputs a JSON summary
the agent can cite as inspiration — never as permission to copy branding.

Usage:
    python scripts/fetch_reference.py https://example.com
    python scripts/fetch_reference.py https://example.com --out reference.json
"""

import argparse
import json
import re
import sys
from urllib.parse import urljoin, urlparse

try:
    import requests
    from bs4 import BeautifulSoup
except ImportError as exc:
    print(f"Missing dependency: {exc.name}. Install with: pip install requests beautifulsoup4", file=sys.stderr)
    sys.exit(1)


def fetch(url):
    try:
        resp = requests.get(url, timeout=15, headers={"User-Agent": "UniDesign-agent/1.0"})
        resp.raise_for_status()
        return resp.text, resp.url
    except requests.RequestException as exc:
        print(f"Failed to fetch {url}: {exc}", file=sys.stderr)
        sys.exit(1)


def extract(html, base_url):
    soup = BeautifulSoup(html, "html.parser")

    title = soup.title.string.strip() if soup.title and soup.title.string else ""

    # Headings give a hint about content hierarchy / information architecture
    headings = []
    for tag in soup.find_all(re.compile("^h[1-6]$")):
        text = tag.get_text(" ", strip=True)
        if text:
            headings.append({"level": int(tag.name[1]), "text": text[:120]})

    # Look for color-ish tokens in inline styles / CSS vars as a heuristic
    color_mentions = set()
    for el in soup.find_all(style=True):
        for m in re.findall(r"#([0-9a-fA-F]{3,8})", el.get("style", "")):
            color_mentions.add("#" + m.lower())

    # Internal links (same domain) hint at IA / navigation structure
    internal_links = []
    seen = set()
    for a in soup.find_all("a", href=True):
        href = urljoin(base_url, a["href"])
        text = a.get_text(" ", strip=True)[:80]
        if urlparse(href).netloc == urlparse(base_url).netloc and href not in seen:
            seen.add(href)
            internal_links.append({"text": text, "url": href})

    # External links may be design-system / pattern references
    external_links = []
    seen_ext = set()
    for a in soup.find_all("a", href=True):
        href = urljoin(base_url, a["href"])
        text = a.get_text(" ", strip=True)[:80]
        if urlparse(href).netloc != urlparse(base_url).netloc and href not in seen_ext:
            seen_ext.add(href)
            external_links.append({"text": text, "url": href})

    return {
        "url": base_url,
        "title": title,
        "headings": headings[:40],
        "color_mentions": sorted(color_mentions)[:20],
        "internal_links": internal_links[:40],
        "external_links": external_links[:20],
    }


def main():
    parser = argparse.ArgumentParser(description="Fetch a reference site and extract design info.")
    parser.add_argument("url", help="Reference website URL")
    parser.add_argument("--out", help="Optional output JSON path")
    args = parser.parse_args()

    html, final_url = fetch(args.url)
    data = extract(html, final_url)

    output = json.dumps(data, indent=2)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(output)
        print(f"Wrote {args.out}")
    else:
        print(output)


if __name__ == "__main__":
    main()
