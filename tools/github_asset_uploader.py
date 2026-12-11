#!/usr/bin/env python3
"""
Upload binary and text assets to a GitHub repository using the Git Data API.

Requirements:
  Python 3.9+
  GH_TOKEN environment variable with Contents: Read and write permission.

Example:
  export GH_TOKEN="github_pat_..."
  python tools/github_asset_uploader.py \
    --repo dryads22/MOTION-GRAPHICS \
    --branch main \
    --base-dir ./exports \
    --file sleeper_master.png=PROJECTS/KALAH-BERNEGOSIASI-DENGAN-TIDUR/04_VISUAL_BIBLE/CHARACTERS/SLEEPER_01_MASTER_V1.0.png \
    --file env_master.png=PROJECTS/KALAH-BERNEGOSIASI-DENGAN-TIDUR/04_VISUAL_BIBLE/ENVIRONMENTS/ENV_BEDROOM_01_MASTER_V1.0.png

The script creates blobs, one tree, one commit, advances the branch with a
non-force update, and verifies each uploaded file through the Contents API.
It never prints the token. Keep individual files below GitHub's 50 MB
recommended limit; use Git LFS for larger assets.
"""
import argparse
import base64
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

API = "https://api.github.com"
API_VERSION = "2022-11-28"


class GitHubError(RuntimeError):
    pass


def request(token, method, url, payload=None):
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Authorization", f"Bearer {token}")
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", API_VERSION)
    if data is not None:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=90) as response:
            raw = response.read()
            return json.loads(raw.decode("utf-8")) if raw else {}
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")
        raise GitHubError(f"GitHub API {exc.code}: {detail}") from exc


def main():
    parser = argparse.ArgumentParser(description="Commit binary/text assets to GitHub.")
    parser.add_argument("--repo", required=True, help="owner/repository")
    parser.add_argument("--branch", default="main")
    parser.add_argument("--base-dir", default=".")
    parser.add_argument("--message", default="Upload project media assets")
    parser.add_argument("--file", action="append", required=True,
                        help="LOCAL_PATH=REPOSITORY_PATH; repeat for multiple files")
    args = parser.parse_args()

    token = os.environ.get("GH_TOKEN")
    if not token:
        sys.exit("Set GH_TOKEN in the environment; never paste a token into chat or commit it.")

    owner_repo = args.repo.strip("/")
    if "/" not in owner_repo:
        sys.exit("--repo must be owner/repository")
    base = Path(args.base_dir).resolve()
    entries = []

    for spec in args.file:
        if "=" not in spec:
            sys.exit(f"Invalid --file value: {spec!r}; expected LOCAL_PATH=REPOSITORY_PATH")
        local_name, repo_path = spec.split("=", 1)
        local_path = (base / local_name).resolve()
        if not local_path.is_file():
            sys.exit(f"File not found: {local_path}")
        size = local_path.stat().st_size
        if size > 50 * 1024 * 1024:
            sys.exit(f"{local_path.name} is {size} bytes; use Git LFS for files above 50 MB.")
        if repo_path.startswith("/") or ".." in Path(repo_path).parts:
            sys.exit(f"Unsafe repository path: {repo_path}")
        raw = local_path.read_bytes()
        encoded = base64.b64encode(raw).decode("ascii")
        entries.append((repo_path.replace("\\", "/"), encoded, size))

    ref_url = f"{API}/repos/{owner_repo}/git/ref/heads/{args.branch}"
    ref = request(token, "GET", ref_url)
    parent_sha = ref["object"]["sha"]
    parent = request(token, "GET", f"{API}/repos/{owner_repo}/git/commits/{parent_sha}")
    base_tree_sha = parent["tree"]["sha"]

    tree_items = []
    for repo_path, encoded, size in entries:
        blob = request(token, "POST", f"{API}/repos/{owner_repo}/git/blobs", {
            "content": encoded, "encoding": "base64"
        })
        tree_items.append({
            "path": repo_path,
            "mode": "100644",
            "type": "blob",
            "sha": blob["sha"]
        })
        print(f"Prepared {repo_path} ({size} bytes)")

    tree = request(token, "POST", f"{API}/repos/{owner_repo}/git/trees", {
        "base_tree": base_tree_sha, "tree": tree_items
    })
    commit = request(token, "POST", f"{API}/repos/{owner_repo}/git/commits", {
        "message": args.message,
        "tree": tree["sha"],
        "parents": [parent_sha]
    })
    request(token, "PATCH", ref_url, {"sha": commit["sha"], "force": False})

    print(f"Committed: {commit['sha']}")
    for repo_path, _, size in entries:
        check = request(token, "GET",
                        f"{API}/repos/{owner_repo}/contents/{repo_path}?ref={args.branch}")
        if check.get("sha") is None:
            raise GitHubError(f"Verification failed for {repo_path}")
        print(f"VERIFIED {repo_path} ({size} bytes): {check['html_url']}")


if __name__ == "__main__":
    try:
        main()
    except (GitHubError, OSError, KeyError) as error:
        sys.exit(str(error))
