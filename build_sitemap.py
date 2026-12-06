#!/usr/bin/env python3
"""Generate sitemap.xml by scanning the repo for .html files."""
import os, datetime, re

HERE = os.path.dirname(os.path.abspath(__file__))
SITE_URL = "https://idanics.github.io/idanics-website"
TODAY = datetime.date.today().isoformat()

# Priority mapping - homepage highest, then top-level, then cap-* details
PRIORITY = {
    "index.html": ("1.0", "weekly"),
    "capabilities.html": ("0.9", "monthly"),
    "markets.html": ("0.8", "monthly"),
    "about.html": ("0.7", "monthly"),
    "contact.html": ("0.7", "yearly"),
    "how-we-build-it.html": ("0.7", "monthly"),
}


def find_html_files():
    files = []
    for f in sorted(os.listdir(HERE)):
        if f.endswith(".html"):
            files.append(f)
    return files


def entry(filename):
    prio, freq = PRIORITY.get(filename, ("0.6", "monthly"))
    url = SITE_URL + ("/" if filename == "index.html" else f"/{filename}")
    return f"""  <url>
    <loc>{url}</loc>
    <lastmod>{TODAY}</lastmod>
    <changefreq>{freq}</changefreq>
    <priority>{prio}</priority>
  </url>"""


def main():
    files = find_html_files()
    body = "\n".join(entry(f) for f in files)
    xml = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{body}
</urlset>
"""
    with open(os.path.join(HERE, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(xml)
    print(f"wrote sitemap with {len(files)} urls")


if __name__ == "__main__":
    main()
