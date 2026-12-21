"""Refresh the live sections of README.md: latest PYCAD commits, videos and posts.

Standard library only. Run by .github/workflows/update-readme.yml.
A source that fails is skipped, so its section keeps the previous content.
"""
import html
import json
import os
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

ORG = "pycadd"
CHANNEL_ID = "UCdYyILlPlehK4fKS5DiuMXQ"
BLOG_FEED = "https://pycad.co/feed/"
README = Path(__file__).resolve().parent.parent / "README.md"


def fetch(url, github=False):
    headers = {"User-Agent": "profile-readme-updater"}
    token = os.environ.get("GITHUB_TOKEN")
    if github:
        headers["Accept"] = "application/vnd.github+json"
        if token:
            headers["Authorization"] = f"Bearer {token}"
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=30) as resp:
        return resp.read()


def day(dt):
    return f"{dt.day} {dt.strftime('%b %Y')}"


def clean(text, limit=90):
    text = " ".join(text.split())
    if len(text) > limit:
        text = text[: limit - 1].rstrip() + "…"
    return html.escape(text, quote=False).replace("|", "&#124;")


def commits_block():
    repos = json.loads(fetch(f"https://api.github.com/orgs/{ORG}/repos?type=public&sort=pushed&per_page=4", github=True))
    rows = []
    for repo in repos[:3]:
        if repo.get("fork") or repo.get("archived"):
            continue
        name = repo["name"]
        data = json.loads(fetch(f"https://api.github.com/repos/{ORG}/{name}/commits?per_page=5", github=True))
        for c in data:
            when = datetime.fromisoformat(c["commit"]["committer"]["date"].replace("Z", "+00:00"))
            rows.append((when, name, c["commit"]["message"].split("\n")[0], c["html_url"]))
    rows.sort(reverse=True)
    lines = ["| Date | Repository | Change |", "|---|---|---|"]
    for when, name, msg, url in rows[:6]:
        date = day(when).replace(" ", "&nbsp;")
        lines.append(f"| {date} | [{name}](https://github.com/{ORG}/{name}) | [{clean(msg)}]({url}) |")
    return "\n".join(lines) if rows else None


def videos_block():
    ns = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015"}
    root = ET.fromstring(fetch(f"https://www.youtube.com/feeds/videos.xml?channel_id={CHANNEL_ID}"))
    cells = []
    for entry in root.findall("a:entry", ns)[:3]:
        vid = entry.find("yt:videoId", ns).text
        title = re.sub(r"\s*#\w+", "", entry.find("a:title", ns).text).strip()
        when = datetime.fromisoformat(entry.find("a:published", ns).text)
        url = f"https://www.youtube.com/watch?v={vid}"
        cells.append(
            f'    <td width="33%" valign="top">\n'
            f'      <a href="{url}"><img src="https://i.ytimg.com/vi/{vid}/mqdefault.jpg" alt="" width="100%"></a><br>\n'
            f'      <a href="{url}">{clean(title, 80)}</a><br>\n'
            f"      <sub>{day(when)}</sub>\n"
            f"    </td>"
        )
    if not cells:
        return None
    return "<table>\n  <tr>\n" + "\n".join(cells) + "\n  </tr>\n</table>"


def posts_block():
    root = ET.fromstring(fetch(BLOG_FEED))
    lines = []
    for item in root.iter("item"):
        title = item.findtext("title", "").strip()
        link = item.findtext("link", "").strip()
        when = parsedate_to_datetime(item.findtext("pubDate"))
        lines.append(f"- [{clean(title, 110)}]({link}) · {day(when)}")
        if len(lines) == 5:
            break
    return "\n".join(lines) if lines else None


def replace(text, name, block):
    pattern = re.compile(rf"(<!-- {name}:start -->\n).*?(<!-- {name}:end -->)", re.S)
    if not pattern.search(text):
        raise SystemExit(f"marker '{name}' not found in README.md")
    return pattern.sub(lambda m: m.group(1) + block + "\n" + m.group(2), text)


def main():
    text = original = README.read_text(encoding="utf-8")
    for name, build in (("commits", commits_block), ("videos", videos_block), ("posts", posts_block)):
        try:
            block = build()
        except Exception as exc:  # keep the old section if a source is down
            print(f"{name}: skipped ({exc})", file=sys.stderr)
            continue
        if block:
            text = replace(text, name, block)
    if text != original:
        stamp = day(datetime.now(timezone.utc))
        text = replace(text, "stamp", f"<sub>These three lists refresh on their own every few hours. Last change: {stamp}.</sub>")
        README.write_text(text, encoding="utf-8")
        print("README.md updated")
    else:
        print("no change")


if __name__ == "__main__":
    main()
