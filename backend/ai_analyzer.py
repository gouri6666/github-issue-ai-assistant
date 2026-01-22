import json
import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "mistral"


def truncate(text: str, limit: int) -> str:
    # Prevent very large issues from overwhelming the model
    if not text:
        return ""
    return text[:limit]


def analyze_issue(issue: dict) -> dict:
    title = truncate(issue.get("title"), 300)
    body = truncate(issue.get("body"), 3000)
    comments = truncate(" ".join(issue.get("comments", [])), 2000)

    prompt = f"""
Analyze the GitHub issue below and return ONLY valid JSON.

Required format:
{{
  "summary": "A one-sentence summary of the user's problem or request.",
  "type": "bug | feature_request | documentation | question | other",
  "priority_score": "1–5 with a brief justification.",
  "suggested_labels": ["2–3 relevant GitHub labels"],
  "potential_impact": "Brief description of impact on users."
}}

Example:
Input:
Title: App crashes on login
Body: App crashes when logging in using Google OAuth.
Comments: []

Output:
{{
  "summary": "The app crashes when users try to log in using Google OAuth.",
  "type": "bug",
  "priority_score": "5 – critical because users cannot access the app.",
  "suggested_labels": ["bug", "login", "oauth"],
  "potential_impact": "Users are blocked from accessing the application."
}}

Now analyze this issue:
Title: {title}
Body: {body}
Comments: {comments}
"""

    payload = {
        "model": MODEL,
        "prompt": prompt,
        "stream": False,
    }

    # Retry once in case the local model is slow to respond
    for _ in range(2):
        try:
            resp = requests.post(OLLAMA_URL, json=payload, timeout=120)
            resp.raise_for_status()
            break
        except requests.RequestException:
            continue
    else:
        raise RuntimeError("Failed to get response from LLM")

    return json.loads(resp.json()["response"])
