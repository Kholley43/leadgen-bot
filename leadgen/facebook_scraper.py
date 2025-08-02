"""Facebook scraping placeholder using facebook-scraper library."""

from datetime import datetime
from facebook_scraper import get_posts  # type: ignore
from keywords import all_terms
from leadgen import db

MAX_COMMENTS = 50
LIMIT_PER_TERM = 10  # facebook-scraper yields a generator


def run():
    for term in all_terms():
        # facebook_scraper does not support search API; we can iterate over pages/groups.
        # Placeholder: fetch from a generic public page search.
        for post in get_posts(search_terms=term, pages=1):  # type: ignore[arg-type]
            if post.get("comments", 0) > MAX_COMMENTS:
                continue
            db.save_lead(
                source="facebook",
                author=post.get("username", "unknown"),
                url=post.get("post_url"),
                title=post.get("post_text", "")[:100],
                snippet=post.get("post_text", "")[:280],
                created_at=post.get("time", datetime.utcnow()),
            )
