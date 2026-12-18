"""List engineering postings published since a cutoff on Greenhouse, Ashby and Lever boards.

Usage:
    python3 scan_boards.py <since-ISO-UTC> gh:gitlab ashby:posthog lever:toptal ...

Each output line: published | board | title | location (and Ashby comp summary) | url
Errors for unknown boards go to stderr so a stale slug never hides results silently.
"""
import datetime
import json
import re
import sys
import urllib.request
from concurrent.futures import ThreadPoolExecutor

TITLE_KEYWORDS = re.compile(
    r"(ai|ml|backend|back-end|devops|sre|reliab|cloud|python|platform|software|golang|"
    r"full ?stack|infrastructure|llm|agent|engineer|developer)",
    re.I,
)
TIMEOUT_SECONDS = 90  # large boards (hundreds of postings) time out with shorter limits


def fetch_json(url):
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    try:
        return json.load(urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS))
    except Exception as error:  # report and keep scanning the other boards
        print("ERR", url, error, file=sys.stderr)
        return None


def scan_board(spec, since):
    kind, slug = spec.split(":", 1)
    found = []
    if kind == "gh":
        data = fetch_json(f"https://boards-api.greenhouse.io/v1/boards/{slug}/jobs") or {"jobs": []}
        for job in data["jobs"]:
            published = job.get("first_published") or job.get("updated_at", "")
            if published >= since and TITLE_KEYWORDS.search(job["title"]):
                found.append((published[:16], slug, job["title"], job["location"]["name"], job["absolute_url"]))
    elif kind == "ashby":
        data = fetch_json(f"https://api.ashbyhq.com/posting-api/job-board/{slug}?includeCompensation=true") or {"jobs": []}
        for job in data["jobs"]:
            published = job.get("publishedAt", "")
            if published >= since and TITLE_KEYWORDS.search(job["title"]):
                comp = (job.get("compensation") or {}).get("compensationTierSummary")
                found.append((published[:16], slug, job["title"], f"{job.get('location')} {comp or ''}".strip(), job["jobUrl"]))
    elif kind == "lever":
        data = fetch_json(f"https://api.lever.co/v0/postings/{slug}?mode=json") or []
        for job in data:
            published = datetime.datetime.fromtimestamp(job["createdAt"] / 1000, datetime.timezone.utc).isoformat()
            if published >= since and TITLE_KEYWORDS.search(job["text"]):
                found.append((published[:16], slug, job["text"], job.get("categories", {}).get("location", ""), job["hostedUrl"]))
    else:
        print("ERR unknown board kind", spec, file=sys.stderr)
    return found


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    since, boards = sys.argv[1], sys.argv[2:]
    with ThreadPoolExecutor(16) as pool:
        for rows in pool.map(lambda spec: scan_board(spec, since), boards):
            for row in rows:
                print(" | ".join(row))


if __name__ == "__main__":
    main()
