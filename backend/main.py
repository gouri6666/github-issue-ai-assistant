from fastapi import FastAPI, HTTPException
from backend.github_client import fetch_issue
from backend.ai_analyzer import analyze_issue

app = FastAPI()


@app.get("/analyze")
def analyze(repo_url: str, issue_number: int):
    # Validate and fetch issue data before sending to the LLM
    try:
        issue = fetch_issue(repo_url, issue_number)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

    try:
        return analyze_issue(issue)
    except Exception:
        raise HTTPException(status_code=500, detail="AI analysis failed")
