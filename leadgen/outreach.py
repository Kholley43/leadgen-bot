"""Outreach message templates and sending helpers (stubs)."""

from string import Template
from typing import Dict

TEMPLATE_TEXT = Template(
    "Hi ${name}, I saw your post about '${problem}'. I run ScorpTech offering ${service}. "
    "Happy to chat and see how I can help!"
)


def render(name: str, problem: str, service: str) -> str:
    return TEMPLATE_TEXT.safe_substitute(name=name, problem=problem, service=service)


# TODO: Implement platform-specific send functions (Reddit PM, FB Messenger, email)
