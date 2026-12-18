"""List recent remote Easy Apply cards from LinkedIn's public job search, one keyword/geoId pair at a time.

Only use this when the user enabled `linkedin_easy_apply` in their profile (see the kit README).

Usage:
    python3 scan_linkedin.py "AI Engineer/91000011;Python Backend/100876405" [window_seconds]

Each output line: job_id | title | company | location | posted | keyword/geoId
Requests are spaced 7 seconds apart and HTTP 429 is retried, because LinkedIn rate-limits fast clients.
"""
import html
import re
import sys
import time
import urllib.parse
import urllib.request

PAUSE_SECONDS = 7
RETRIES = 3


def field(pattern, card):
    match = re.search(pattern, card, re.S)
    return html.unescape(match.group(1)).strip() if match else ""


def search(keyword, geo_id, window_seconds):
    query = urllib.parse.urlencode({
        "keywords": keyword, "geoId": geo_id, "f_TPR": f"r{window_seconds}",
        "f_WT": "2", "f_AL": "true", "start": 0,
    })
    url = "https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search?" + query
    for _ in range(RETRIES):
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            page = urllib.request.urlopen(request, timeout=20).read().decode()
        except Exception as error:
            print("ERR", keyword, geo_id, error, file=sys.stderr)
            time.sleep(20)
            continue
        for card in page.split("<li"):
            job_id = re.search(r"jobPosting:(\d+)", card)
            if not job_id:
                continue
            print(" | ".join([
                job_id.group(1),
                field(r"base-search-card__title[^>]*>\s*(.*?)\s*<", card),
                field(r"base-search-card__subtitle.*?>\s*(?:<a[^>]*>)?\s*(.*?)\s*<", card),
                field(r"job-search-card__location[^>]*>\s*(.*?)\s*<", card),
                field(r"<time[^>]*>\s*(.*?)\s*<", card),
                f"{keyword}/{geo_id}",
            ]), flush=True)
        print("OK", keyword, geo_id, file=sys.stderr)
        return


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    window = sys.argv[2] if len(sys.argv) > 2 else "7200"
    for pair in sys.argv[1].split(";"):
        keyword, geo_id = pair.rsplit("/", 1)
        search(keyword, geo_id, window)
        time.sleep(PAUSE_SECONDS)


if __name__ == "__main__":
    main()
