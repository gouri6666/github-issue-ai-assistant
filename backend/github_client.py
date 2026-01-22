import requests

GITHUB_API = "https://api.github.com/repos"


def fetch_issue(repo_url: str, issue_number: int) -> dict:
    if issue_number < 1:
        raise ValueError("Issue number must be greater than 0")

    parts = repo_url.rstrip("/").split("/")
    owner, repo = parts[-2], parts[-1]

    issue_url = f"{GITHUB_API}/{owner}/{repo}/issues/{issue_number}"
    comments_url = f"{issue_url}/comments"

    issue_resp = requests.get(issue_url)
    if issue_resp.status_code == 404:
        raise ValueError("Issue not found")
    if issue_resp.status_code == 403:
        raise ValueError("GitHub API rate limit exceeded")

    issue_resp.raise_for_status()
    issue = issue_resp.json()

    # GitHub exposes pull requests via the issues endpoint as well
    if "pull_request" in issue:
        raise ValueError("Provided number refers to a pull request, not an issue")

    comments_resp = requests.get(comments_url)
    comments_resp.raise_for_status()

    comments = [c.get("body", "") for c in comments_resp.json()]

    return {
        "title": issue.get("title", ""),
        "body": issue.get("body", ""),
        "comments": comments,
    }
