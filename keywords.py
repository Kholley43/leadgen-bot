# keywords.py
"""Centralized keyword and search-operator lists for the lead-generation bot.

Edit this file to adjust or expand phrases. Each list should be short,
focused phrases you would actually type into a platform's search bar.

Usage
-----
from keywords import KEYWORDS
for category, terms in KEYWORDS.items():
    ...
"""

from typing import Dict, List

# Mapping of service category → list of search phrases
KEYWORDS: Dict[str, List[str]] = {
    "Web Development": [
        "need a website",
        "looking for a web developer",
        "build me a website",
        "WordPress help",
        "Shopify setup",
    ],
    "Application Development": [
        "need a mobile app",
        "custom app developer",
        "web app for my business",
        "booking system developer",
        "ecommerce app builder",
    ],
    "Database Creation": [
        "need a database",
        "Access database help",
        "data migration support",
        "SQL developer needed",
        "database optimization",
    ],
    "Cybersecurity Solutions": [
        "website security help",
        "need cybersecurity expert",
        "protect my site from hackers",
        "security audit for website",
        "vulnerability assessment",
    ],
    "AI Integration": [
        "AI for my business",
        "need machine learning developer",
        "automate my workflow with AI",
        "predictive analytics help",
        "NLP integration",
    ],
    "Custom Software Development": [
        "custom software for my business",
        "legacy system upgrade",
        "API integration help",
        "DevOps support",
        "software developer needed",
    ],
    "IT Consulting": [
        "IT strategy help",
        "digital transformation advice",
        "tech consultant needed",
        "optimize my business tech",
        "IT governance support",
    ],
    "Screen Repair": [
        "phone screen repair near me",
        "tablet screen cracked",
        "laptop screen replacement",
        "smartwatch screen fix",
        "same-day screen repair",
    ],
}


def all_terms() -> List[str]:
    """Return a flat list of all keyword phrases."""
    return [term for terms in KEYWORDS.values() for term in terms]


if __name__ == "__main__":
    print("Loaded", len(all_terms()), "phrases across", len(KEYWORDS), "categories.")
