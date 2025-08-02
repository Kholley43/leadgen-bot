"""Reddit scraping logic using PRAW."""

from datetime import datetime
import os
import praw

from keywords import all_terms
from leadgen import db

# Environment variables for Reddit API credentials
CLIENT_ID = os.getenv("REDDIT_CLIENT_ID")
CLIENT_SECRET = os.getenv("REDDIT_CLIENT_SECRET")
USER_AGENT = os.getenv("REDDIT_USER_AGENT", "leadgen_bot/0.1")

reddit = praw.Reddit(
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET,
    user_agent=USER_AGENT,
    check_for_updates=False,
    ratelimit_seconds=60,
)


MAX_COMMENTS = 50
LIMIT_PER_TERM = 25


def run():
    for term in all_terms():
        for submission in reddit.subreddit("all").search(term, sort="new", limit=LIMIT_PER_TERM):
            if submission.num_comments > MAX_COMMENTS:
                continue
            db.save_lead(
                source="reddit",
                author=str(submission.author),
                url=submission.url,
                title=submission.title,
                snippet=submission.selftext[:280],
                created_at=datetime.utcfromtimestamp(submission.created_utc),
            )
