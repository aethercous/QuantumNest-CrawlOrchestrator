from __future__ import annotations
import json
from openai import OpenAI
from .config import OPENAI_API_KEY, OPENAI_MODEL

def rank_links(goal: str, candidates: list[str], seen_text_sample: str) -> list[str]:
    if not candidates:
        return []
    if not OPENAI_API_KEY:
        raise RuntimeError("OPENAI_API_KEY missing — see DIRECTIONS.md")
    client = OpenAI(api_key=OPENAI_API_KEY)
    prompt = (
        f"Goal: {goal}\nPage snippet: {seen_text_sample[:1500]}\n"
        f"Candidate links:\n" + "\n".join(f"- {u}" for u in candidates[:40]) +
        "\nReturn JSON {\"ordered\": [urls best-first]}."
    )
    resp = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[
            {"role": "system", "content": "You are QuantumNest CrawlOrchestrator."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.1,
        response_format={"type": "json_object"},
    )
    data = json.loads(resp.choices[0].message.content or "{}")
    ordered = data.get("ordered") or candidates
    # keep only known candidates
    known = set(candidates)
    return [u for u in ordered if u in known] + [u for u in candidates if u not in ordered]
