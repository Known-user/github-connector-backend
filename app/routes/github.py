from fastapi import APIRouter, HTTPException
from app.services.github_service import get_repositories, create_issue, get_issues

def format_repos(data):
    return [
        {
            "name": repo["name"],
            "url": repo["html_url"],
            "private": repo["private"]
        }
        for repo in data
    ]
router = APIRouter()

@router.get("/repos")
def fetch_repos(page: int = 1, per_page: int = 10):
    repos = get_repositories(page, per_page)

    if isinstance(repos, dict) and "error" in repos:
        raise HTTPException(status_code=400, detail=repos)

    return format_repos(repos)

@router.get("/issues")
def fetch_issues(owner: str, repo: str):
    result = get_issues(owner, repo)

    if isinstance(result, dict) and "error" in result:
        raise HTTPException(status_code=400, detail=result)

    return result


@router.post("/create-issue")
def create_issue_route(data: dict):
    if not all(k in data for k in ["owner", "repo", "title"]):
        raise HTTPException(status_code=400, detail="Missing required fields")

    result = create_issue(
        owner=data["owner"],
        repo=data["repo"],
        title=data["title"],
        body=data.get("body", "")
    )

    if isinstance(result, dict) and "error" in result:
        raise HTTPException(status_code=400, detail=result)

    return result