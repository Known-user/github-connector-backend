import requests
from app.config.settings import GITHUB_TOKEN, BASE_URL

headers = {
    "Authorization": f"Bearer {GITHUB_TOKEN}",
    "Accept": "application/vnd.github+json"
}

def get_repositories(page=1, per_page=10):
    url = f"{BASE_URL}/user/repos?page={page}&per_page={per_page}"
    
    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        return {
            "error": "Failed to fetch repositories",
            "details": response.json()
        }

    return response.json()

def get_issues(owner, repo):
    url = f"{BASE_URL}/repos/{owner}/{repo}/issues"

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        return {
            "error": "Failed to fetch issues",
            "details": response.json()
        }

    return response.json()

def create_issue(owner, repo, title, body):
    url = f"{BASE_URL}/repos/{owner}/{repo}/issues"

    payload = {
        "title": title,
        "body": body
    }

    response = requests.post(url, json=payload, headers=headers)

    if response.status_code not in [200, 201]:
        return {
            "error": "Failed to create issue",
            "details": response.json()
        }

    return response.json()