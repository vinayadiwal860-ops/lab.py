"""
Upload files to a GitHub repository using the GitHub REST API.

Setup:
    pip install requests
    Create a Personal Access Token (GitHub > Settings > Developer settings >
    Personal access tokens) with "repo" / "Contents: write" permission.

    Linux/Mac:  export GITHUB_TOKEN="your_token_here"
    Windows:    set GITHUB_TOKEN=your_token_here

Usage:
    python github_upload.py OWNER REPO file1.py [file2.txt ...] [--branch main] [--folder src]

Example:
    python github_upload.py myusername my-repo main.py README.md --folder code
"""

import argparse
import base64
import os
import sys

import requests

API = "https://api.github.com"


def upload_file(token, owner, repo, local_path, repo_path, branch, message):
    url = f"{API}/repos/{owner}/{repo}/contents/{repo_path}"
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json",
    }

    with open(local_path, "rb") as f:
        content = base64.b64encode(f.read()).decode("utf-8")

    # If the file already exists, GitHub needs its current SHA to update it
    sha = None
    r = requests.get(url, headers=headers, params={"ref": branch})
    if r.status_code == 200:
        sha = r.json()["sha"]

    payload = {"message": message, "content": content, "branch": branch}
    if sha:
        payload["sha"] = sha

    r = requests.put(url, headers=headers, json=payload)
    if r.status_code in (200, 201):
        action = "Updated" if sha else "Created"
        print(f"{action}: {repo_path}")
    else:
        print(f"Failed: {repo_path} -> {r.status_code} {r.json().get('message')}")


def main():
    parser = argparse.ArgumentParser(description="Upload files to GitHub")
    parser.add_argument("owner", help="GitHub username or organisation")
    parser.add_argument("repo", help="Repository name")
    parser.add_argument("files", nargs="+", help="Local files to upload")
    parser.add_argument("--branch", default="main")
    parser.add_argument("--folder", default="", help="Folder inside the repo")
    parser.add_argument("--message", default="Upload via Python script")
    args = parser.parse_args()

    token = os.environ.get("GITHUB_TOKEN")
    if not token:
        sys.exit("Set the GITHUB_TOKEN environment variable first.")

    for path in args.files:
        if not os.path.isfile(path):
            print(f"Skipping (not found): {path}")
            continue
        name = os.path.basename(path)
        repo_path = f"{args.folder.strip('/')}/{name}" if args.folder else name
        upload_file(token, args.owner, args.repo, path, repo_path,
                    args.branch, args.message)


if __name__ == "__main__":
    main()
