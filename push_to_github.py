import os
import getpass
import requests
from dulwich import porcelain

REPO_DIR = os.path.dirname(os.path.abspath(__file__))
OWNER = "70177807-rgb"
REPO_NAME = "AI101-ML-Assignment-70177807"


def main():
    token = os.environ.get("GITHUB_TOKEN") or getpass.getpass("Enter GitHub Personal Access Token: ").strip()
    if not token:
        raise SystemExit("No token provided.")

    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
    }

    # 1. Check or create repository (set private=False for final submission, or True while reviewing)
    check = requests.get(f"https://api.github.com/repos/{OWNER}/{REPO_NAME}", headers=headers, timeout=20)
    if check.status_code == 404:
        print(f"Creating repository {OWNER}/{REPO_NAME}...")
        resp = requests.post(
            "https://api.github.com/user/repos",
            headers=headers,
            json={
                "name": REPO_NAME,
                "description": "AI-101 Machine Learning Assignment (All 9 Tasks across Numerical, Mixed, and Seq2Seq Modalities) — Abdullah Masood (70177807)",
                "private": False,
                "auto_init": False,
            },
            timeout=20,
        )
        resp.raise_for_status()
        print("Repository created:", resp.json()["html_url"])
    elif check.ok:
        print("Repository already exists:", check.json()["html_url"])
    else:
        raise SystemExit(f"GitHub API error {check.status_code}: {check.text}")

    # 2. Push branch 'main' and tag 'submission' via Dulwich
    remote_url = f"https://github.com/{OWNER}/{REPO_NAME}.git"
    print(f"Pushing main and tag 'submission' to {remote_url}...")
    porcelain.push(
        REPO_DIR,
        remote_location=remote_url,
        refspecs=[b"refs/heads/main:refs/heads/main", b"refs/tags/submission:refs/tags/submission"],
        username=OWNER,
        password=token,
    )
    print(f"Done! Verify in incognito browser: https://github.com/{OWNER}/{REPO_NAME}")


if __name__ == "__main__":
    main()
