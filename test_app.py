import pytest
from fastapi.testclient import TestClient

from app import app

client = TestClient(app)


@pytest.mark.parametrize(
    "question,count,reason",
    [
        ("Article 14 and equality", 1, "source_overview"),
        ("My personal laptop is faulty", 1, "source_overview"),
        ("RTI request to municipal council", 1, "source_overview"),
        (
            "My personal item is defective and I need government records",
            2,
            "source_overview",
        ),
        ("RTI for a private company", 0, "missing_authority"),
        ("A defective laptop", 0, "missing_purpose"),
        ("Unequal treatment", 0, "missing_actor"),
        ("Divorce", 0, "outside_scope"),
        ("RTI deadline tomorrow", 0, "urgent_help"),
        ("State rules on consumer protection", 0, "outside_scope"),
    ],
)
def test_routes(question, count, reason):
    answer = client.post("/ask", json={"question": question}).json()
    assert len(answer["claims"]) == count and answer["reason_code"] == reason
    assert all(c["url"].startswith("https://") for c in answer["claims"])


def test_invalid():
    assert client.post("/ask", json={"question": "  "}).status_code == 422
    assert client.post("/ask", json={"question": "x" * 2001}).status_code == 422
