"""APScheduler setup to run scrapers at intervals."""

from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime

# Scraper modules
from leadgen import reddit_scraper, facebook_scraper, forum_scraper


def start(block: bool = True) -> BackgroundScheduler:  # pragma: no cover
    scheduler = BackgroundScheduler()
    scheduler.add_job(reddit_scraper.run, "interval", minutes=15, id="reddit_scraper")
    scheduler.add_job(facebook_scraper.run, "interval", minutes=15, id="facebook_scraper")
    scheduler.add_job(forum_scraper.run, "interval", minutes=30, id="forum_scraper")

    scheduler.start()
    print(f"Scheduler started at {datetime.utcnow()} UTC")
    if block:
        try:
            # Keep the main thread alive.
            while True:
                pass
        except (KeyboardInterrupt, SystemExit):
            scheduler.shutdown()
    return scheduler


if __name__ == "__main__":
    start()
