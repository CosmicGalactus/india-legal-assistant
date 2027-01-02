"""Offline, fixed-source legal information finder. No user text is persisted."""

import re
from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel, ConfigDict, Field

app = FastAPI(title="India legal sources")
HELP = "https://nalsa.gov.in/about-nalsa/"
SOURCES = {
    "constitutional_rights": {
        "title": "Constitution of India · Articles 12 and 14",
        "kind": "Constitution · India",
        "url": "https://www.legislative.gov.in/static/uploads/2025/08/7af1daa22d65f9d04c00ae9b9aa5a799.pdf#page=62",
        "excerpt": "equality before the law or the equal protection of the laws",
        "summary": "Article 14 addresses equal treatment by the State within India. Article 12 helps identify which bodies count as the State for this part of the Constitution.",
        "limit": "Whether a particular body or difference in treatment falls within these provisions requires further assessment.",
    },
    "consumer": {
        "title": "Consumer Protection Act, 2019 · Section 2(7), (10) and (11)",
        "kind": "Central statute · India",
        "url": "https://www.indiacode.nic.in/bitstream/123456789/15256/1/a2019-35.pdf#page=6",
        "excerpt": "fault, imperfection or shortcoming",
        "summary": "The Act distinguishes defects in goods from deficiencies in services. Check the purchase purpose and the promised standard against these definitions.",
        "limit": "Resale and commercial use can affect consumer status. The livelihood exception in section 2(7) has specific conditions. A refund is not automatic.",
    },
    "right_to_information": {
        "title": "Right to Information Act, 2005 · Sections 3, 6 and 8",
        "kind": "Central statute · India",
        "url": "https://upload.indiacode.nic.in/showfile?actid=AC_CEN_26_36_00004_200522_1517807322955&filename=a2005-22.pdf&type=actfile#page=9",
        "excerpt": "in writing or through electronic means",
        "summary": "Section 3 concerns citizens. Section 6 describes how to request specified information from a public authority through the relevant information officer.",
        "limit": "Section 8 contains exemptions. The records, authority and applicable rules matter. Disclosure cannot be guaranteed.",
    },
}
patterns = {
    "constitutional_rights": r"article\s*14|equal protection|equality|unequal treatment|discriminat\w*",
    "consumer": r"consumer protection|defective|faulty|defect|refund|poor service|broken product|damaged item|deficiency in service",
    "right_to_information": r"rti|right to information|public records|government records|request records|information officer",
}


class Question(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    question: str = Field(min_length=3, max_length=2000)


@app.get("/")
def home():
    return FileResponse(Path(__file__).with_name("index.html"))


@app.post("/ask")
def ask(body: Question):
    q = body.question.casefold()

    def has(pattern):
        return bool(re.search(r"\b(?:" + pattern + r")\b", q))

    topics = [k for k, p in patterns.items() if has(p)]

    def respond(outcome, reason, follow=None):
        allowed = topics if outcome == "answered" else []
        return {
            "outcome": outcome,
            "candidate_topics": topics,
            "reason_code": reason,
            "follow_up": follow,
            "corpus_snapshot": "india-legal-v1",
            "help_url": HELP,
            "claims": [dict(source_id=k, **SOURCES[k]) for k in allowed],
        }

    if has(
        r"detained|detention|arrest\w*|danger|violence|threat\w*|deadline|urgent|custody"
    ):
        return respond("insufficient_evidence", "urgent_help")
    if not topics or has(
        r"state rules?|state law|case law|judgment|historical|amendment\w*|limitation period|criminal|divorce|eviction|before 20\d\d|in (?:19|20)\d\d"
    ):
        return respond("insufficient_evidence", "outside_scope")
    if "right_to_information" in topics and not has(
        r"section 6|what is rti|public authority|municipal\w*|government|department|council|ministry|panchayat|public university"
    ):
        return respond(
            "needs_clarification",
            "missing_authority",
            "Which public authority holds the records you want?",
        )
    if "constitutional_rights" in topics and not has(
        r"article\s*14|state|government|municipal\w*|public authority|public university"
    ):
        return respond(
            "needs_clarification",
            "missing_actor",
            "Who treated you differently, and is it a government body?",
        )
    if "consumer" in topics and not has(
        r"section 2|consumer protection|personal|household|commercial|resale|business|self.employment"
    ):
        return respond(
            "needs_clarification",
            "missing_purpose",
            "Was the purchase for personal use, resale or business use?",
        )
    return respond("answered", "source_overview")
