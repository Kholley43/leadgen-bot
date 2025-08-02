"""Generic forum/web scraper placeholder using requests + BeautifulSoup."""

from datetime import datetime
from typing import List
import requests
from bs4 import BeautifulSoup  # type: ignore

from keywords import all_terms
from leadgen import db

MAX_COMMENTS = 50  # Not always available, skip if cannot determine

# List of forum URLs to search; can add more.
FORUM_URLS: List[str] = [
    "https://www.freewebsitetemplates.com/forums/",
]


def run():
    for term in all_terms():
        for base_url in FORUM_URLS:
            resp = requests.get(base_url, timeout=10)
            resp.raise_for_status()
            soup = BeautifulSoup(resp.text, "html.parser")
            # Very rudimentary matching on whole page text.
            if term.lower() in soup.get_text().lower():
                db.save_lead(
                    source="forum",
                    author="unknown",
                    url=base_url,
                    title=f"Match for '{term}' on forum",
                    snippet=soup.get_text()[:280],
                    created_at=datetime.utcnow(),
                )
