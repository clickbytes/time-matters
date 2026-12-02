"""Reuse a completed main push workflow and its book for the checked-out tag."""
import json
import os
import subprocess
import time
from pathlib import Path


def main_book(repo, sha, request, sleep=time.sleep, attempts=60):
    endpoint = (f"repos/{repo}/actions/workflows/tests.yml/runs"
                f"?branch=main&event=push&head_sha={sha}&per_page=100")
    for attempt in range(attempts):
        runs = [r for r in request(endpoint)["workflow_runs"]
                if r["head_sha"] == sha and r["head_branch"] == "main" and r["event"] == "push"]
        pending = False
        for run in runs:
            if run["status"] != "completed":
                pending = True
                continue
            if run["conclusion"] == "success":
                assets = request(f"repos/{repo}/actions/runs/{run['id']}/artifacts?name=hrcm-book")
                for asset in assets["artifacts"]:
                    if asset["name"] == "hrcm-book" and not asset["expired"] and asset["size_in_bytes"] > 0:
                        return run["id"], asset["id"]
        # Give the simultaneous main push time to appear. A running main gets 15 minutes.
        if not pending and (runs or attempt >= 2):
            break
        if attempt + 1 < attempts:
            sleep(15)
    return None


def api(endpoint):
    return json.loads(subprocess.check_output(["gh", "api", endpoint], timeout=30))


if __name__ == "__main__":
    repo = os.environ["GITHUB_REPOSITORY"]
    sha = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    try:
        book = main_book(repo, sha, api)
    except (OSError, ValueError, KeyError, subprocess.SubprocessError) as exc:
        print(f"Cannot confirm main CI ({exc}). Running full verification.")
        book = None
    if book:
        run, artifact = book
        url = f"https://github.com/{repo}/actions/runs/{run}/artifacts/{artifact}"
        summary = f"Verified main push for `{sha}` with [downloadable book]({url})."
    else:
        summary = f"Running full tests and building a book for `{sha}`."
    print(summary)
    with Path(os.environ["GITHUB_STEP_SUMMARY"]).open("a", encoding="utf-8") as file:
        print(summary, file=file)
    with Path(os.environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as file:
        print("reuse=" + ("true" if book else "false"), file=file)
