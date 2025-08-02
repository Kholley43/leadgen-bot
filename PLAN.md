# Real-Time Lead Generation Bot – Execution Plan

## 1. Goals
1. Capture fresh, low-competition posts where people request tech help (websites, apps, AI, repairs, general help).
2. Store leads centrally with context and prevent duplicates.
3. Provide quick review & one-click outreach with customizable templates.
4. Operate **100 % free** (no paid APIs) and remain lightweight/efficient so it can run on low-cost hosting or a local machine.

---

## 2. Constraints
- **Free tools/APIs only** – Reddit via PRAW (free), Facebook via open-source `facebook-scraper` (no Graph API fees), forums via regular HTTP + BeautifulSoup or Google site operators (anonymous requests).
- **Low resource usage** – single-process, scheduled polling (no heavy real-time streaming services).
- **Ethical & compliant** – respect platform rate limits; configurable delays.

---

## 3. Tech Stack
| Purpose                | Tool / Library                 | Notes |
|------------------------|---------------------------------|-------|
| Language               | Python 3.11                     | Widely supported, batteries-included |
| Reddit scraping        | `praw`                          | Free read-only access |
| Facebook scraping      | `facebook-scraper`              | HTML-based, no API keys |
| Generic forums         | `requests`, `beautifulsoup4`    | Custom selectors |
| Scheduling             | `APScheduler`                   | In-process cron-like jobs |
| Storage                | `sqlite3` (std lib)             | Zero-config embedded DB |
| Env config             | `python-dotenv`                 | Keeps secrets out of code |
| Command-line UI        | `rich` (optional)               | Pretty tables for lead review |

All libraries are MIT/BSD/Apache licensed and cost-free.

---

## 4. High-Level Architecture
```
          +-------------+        scheduled (APS)       +------------------+
          |   Scraper   | ---►  every X minutes  ───►  |   Leads DB (SQLite)
          +-------------+                             +------------------+
                 │                                            ▲
                 ▼                                            │
          +-----------------+         manual review           │
          |  Review CLI /   | ◄───────────────────────────────┘
          |  Dashboard      |            trigger outreach
          +-----------------+
                                send via platform API / UI
```

### Modules
1. **`keywords.py`** – central list of search terms per service category.
2. **`db.py`** – functions for creating tables and CRUD operations.
3. **Scrapers**
   - `reddit_scraper.py`
   - `facebook_scraper.py`
   - `forum_scraper.py`
4. **`scheduler.py`** – sets up APScheduler jobs.
5. **`outreach.py`** – message templates & send helpers.
6. **`cli.py`** – review & action interface (optionally with `rich`).

---

## 5. Database Schema (SQLite)
```
leads(
  id INTEGER PRIMARY KEY,
  source TEXT,         -- reddit / facebook / forum
  author TEXT,
  url TEXT UNIQUE,
  title TEXT,
  snippet TEXT,
  created_at DATETIME,
  status TEXT DEFAULT 'new',   -- new / contacted / converted / ignored
  last_contacted DATETIME
)

outreach(
  id INTEGER PRIMARY KEY,
  lead_id INTEGER REFERENCES leads(id),
  channel TEXT,        -- reddit_pm / fb_msg / email
  message TEXT,
  sent_at DATETIME
)
```

---

## 6. Keyword & Search Rules
*(maintained in **`keywords.py`** – editable list)*

| Category | Example Terms | Facebook / Web Operators |
|----------|---------------|--------------------------|
| Web Dev  | "need a website", "fix my website" | site:facebook.com "need a website" |
| App Dev  | "build an app", "mobile app help" | |
| AI / Chatbot | "add AI to", "need chatbot" | |
| Screen Repair | "broken laptop screen", "phone screen repair" | |
| General Tech Help | "tech help", "computer problem" | |

Filter logic: skip posts with more than **50 comments** or older than **48 h**.

---

## 7. Implementation Milestones
1. **Keywords** – compile & unit-test filters.
2. **Project bootstrap** – git repo, virtualenv, requirements.txt, folder skeleton.
3. **Reddit scraper (MVP)** – prove end-to-end flow (scrape, store, review, outreach).
4. Facebook & forum scrapers.
5. Review CLI & message templates.
6. Scheduling & automation.
7. Polish, logging, exception handling.

---

## 8. Efficiency Tips
- Cache subreddit search results to avoid duplicate API calls.
- Use SQLite indices on `url` and `created_at`.
- Batch DB writes inside a single transaction per run.
- Keep APScheduler intervals reasonable (e.g. every 15 min) to stay under rate limits.
- Defer heavy HTML parsing (BeautifulSoup) until after simple keyword checks to skip noise early.

---

## 9. Next Immediate Task
➡️ **Finish `keywords.py` with inclusion/exclusion lists and helper to load them.**

---

_This plan file will be updated as we progress; each section maps directly to TODO items in our tracker._
