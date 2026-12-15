"""Validate the numbered portfolio and optionally retrieve public repository heads."""
import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import re
from urllib.error import HTTPError, URLError
from urllib.parse import unquote, quote
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
OWNER = "douglascorreacavasso"
ROW = re.compile(r"^\|\s*(\d+)\s*\|\s*\[[^\]]+\]\(https://github\.com/" + OWNER + r"/([A-Za-z0-9_.-]+)\)\s*\|(.+)$")
LINK = re.compile(r"\[[^\]]+\]\(([^)]+)\)")


def read_rows(path):
    rows = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not re.match(r"^\|\s*\d+\s*\|", line):
            continue
        match = ROW.match(line)
        if not match:
            raise ValueError(f"Invalid numbered row: {path.name}: {line[:80]}")
        num = int(match[1])
        if num in rows:
            raise ValueError(f"Duplicate number: {num}")
        rows[num] = {"repo": match[2], "links": LINK.findall(match[3]),
                     "cells": [x.strip() for x in match[3].strip().rstrip("|").split("|")]}
    if not rows or sorted(rows) != list(range(1, max(rows) + 1)):
        raise ValueError(f"Missing project numbers in {path.name}")
    if len({r["repo"].casefold() for r in rows.values()}) != len(rows):
        raise ValueError(f"Duplicate repository in {path.name}")
    return rows


def audit_local(root):
    index = read_rows(root / "INDICE-ATUALIZADO.md")
    queue = read_rows(root / "CONTINUIDADE-56.md")
    if {n:r["repo"] for n,r in index.items()} != {n:r["repo"] for n,r in queue.items()}:
        raise ValueError("Index and continuity queue disagree")
    missing = []
    for num, row in index.items():
        row["task"] = queue[num]["cells"][0] if queue[num]["cells"] else ""
        row["continuity"] = queue[num]["cells"][1] if len(queue[num]["cells"]) > 1 else ""
        if not row["links"]:
            missing.append({"number": num, "path": "no documentation link"})
        for link in dict.fromkeys(row["links"] + queue[num]["links"]):
            if "://" in link or link.startswith("#"):
                continue
            relative = unquote(link.split("#", 1)[0])
            target = (root / relative).resolve()
            if not target.is_relative_to(root.resolve()) or not target.is_file():
                missing.append({"number": num, "path": relative})
    return index, missing


def head(repo, token=None):
    url = f"https://api.github.com/repos/{OWNER}/{quote(repo, safe='')}/commits?per_page=1"
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "documenta-o-base-audit",
               "X-GitHub-Api-Version": "2022-11-28"}
    if token:
        headers["Authorization"] = "Bearer " + token
    try:
        with urlopen(Request(url, headers=headers), timeout=15) as response:
            data = json.load(response)
        if not data:
            return {"status": "empty"}
        sha = data[0]["sha"]
        if not re.fullmatch("[0-9a-f]{40}", sha):
            raise ValueError("Invalid commit SHA")
        return {"status": "head_observed", "sha": sha,
                "committed_at": data[0]["commit"]["committer"]["date"],
                "url": f"https://github.com/{OWNER}/{repo}/commit/{sha}"}
    except HTTPError as exc:
        return {"status": ("empty_or_conflict" if exc.code == 409 else
                           "not_found_or_restricted" if exc.code == 404 else "http_error"),
                "http_status": exc.code}
    except (URLError, TimeoutError, ValueError, KeyError, TypeError, IndexError):
        return {"status": "unverified"}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--remote", action="store_true", help="Read public default-branch heads")
    p.add_argument("--out", type=Path, default=Path("auditoria-portfolio.json"))
    a = p.parse_args()
    rows, missing = audit_local(ROOT)
    projects = []
    for n, row in sorted(rows.items()):
        item = {"number": n, "repository": OWNER + "/" + row["repo"],
                "task": row["task"], "continuity": row["continuity"]}
        item.update(head(row["repo"], os.getenv("GITHUB_TOKEN")) if a.remote else {"status": "not_checked"})
        projects.append(item)
    report = {"schema": 2, "generated_at_utc": datetime.now(timezone.utc).isoformat(),
              "project_count": len(rows), "missing_document_links": missing,
              "projects": projects, "note": "HEAD observation is not a test or proof of functionality."}
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"{len(rows)} projects; {len(missing)} broken local document links")
    if a.remote:
        print(f"{sum(x['status']=='head_observed' for x in projects)} heads observed; other statuses in report")
    return int(bool(missing))


if __name__ == "__main__":
    raise SystemExit(main())
