"""Fail the deploy job when the new revision never fully takes over.

Docker can accept a deploy and then pause it, leaving old and new containers
(or only old ones) running. CapRover still reports success.
Usage: python deployment/wait_for_rollout.py <url> <expected revision> [header]
The header names what to compare: the web revision by default, or
X-Worker-Revisions, which lists every running worker's revision.
"""

import http.client
import sys
import time
import urllib.request

REVISION_HEADER = "X-Deployment-Revision"
CONSECUTIVE = 30
TIMEOUT_SECONDS = 15 * 60


def live_revision(url, header=REVISION_HEADER):
    request = urllib.request.Request(url, headers={"User-Agent": "browse-awesome-deploy-check"})
    try:
        # A new connection each time, so Docker can route it to any running container.
        with urllib.request.urlopen(request, timeout=10) as response:
            return response.headers.get(header) or f"no {header} header"
    except (OSError, http.client.HTTPException) as error:
        return f"request failed: {error}"


def wait_for_rollout(url, expected, *, fetch=live_revision, clock=time.monotonic, sleep=time.sleep):
    """Return None once CONSECUTIVE answers match, else what else was answering."""
    deadline = clock() + TIMEOUT_SECONDS
    streak, others = 0, {}
    while clock() < deadline:
        revision = fetch(url)
        if revision == expected:
            streak += 1
            if streak >= CONSECUTIVE:
                return None
            sleep(0.5)
        else:
            streak = 0
            others[revision] = others.get(revision, 0) + 1
            sleep(5)
    return others


def main(url, expected, header=REVISION_HEADER):
    others = wait_for_rollout(url, expected, fetch=lambda url: live_revision(url, header))
    if others is None:
        print(f"{CONSECUTIVE} answers in a row had {header}: {expected}.")
        return 0
    print(f"::error::{header} did not settle on {expected} within {TIMEOUT_SECONDS // 60} minutes.")
    for revision, count in others.items():
        print(f"  {count} other answers: {revision}")
    print(
        "The rollout may be paused. Re-run this job to restart it, unless a newer deploy is live."
    )
    return 1


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:4]))
