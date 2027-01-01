"""Deploy web and workers to CapRover, and retry a rollout that Docker paused.

Docker on this server sometimes loses a new container before it starts ("No such
container") and pauses the rollout, so old and new versions keep running together.
Deploying the same image again restarts the rollout.
Usage: python deployment/deploy.py <image> <revision>
"""

import os
import sys

import wait_for_rollout as rollout

ATTEMPTS = 3
CHECK_URL = "https://browseawesome.com/indexnow-key.txt?workers=1"


def deploy_until_settled(targets, deploy, settled, attempts=ATTEMPTS):
    """Deploy every app, then again only those that did not settle. Return what is left."""
    pending = list(targets)
    for attempt in range(1, attempts + 1):
        for app in pending:
            print(f"Attempt {attempt} of {attempts}: deploying {app}.", flush=True)
            deploy(app)
        pending = [app for app in pending if not settled(app)]
        if not pending:
            break
    return pending


def request_deploy(deploy_app, app, image):
    """Ask CapRover to deploy. Its proxy gives up after two minutes, but the deploy goes on.

    The proxy then answers with an HTML page that isn't valid JSON. Whether the
    deploy worked is for the rollout check to say.
    """
    try:
        deploy_app(app, image_name=image)
    except ValueError:
        print(f"CapRover gave no readable answer for {app}. Checking the rollout.", flush=True)


def main(image, revision):
    from caprover_api.caprover_api import CaproverAPI

    cap = CaproverAPI(os.environ["CAPROVER_SERVER"], os.environ["CAPROVER_PASSWORD"])
    web = os.environ["CAPROVER_APP_NAME"]
    headers = {web: "X-Deployment-Revision", f"{web}-workers": "X-Worker-Revisions"}
    stuck = deploy_until_settled(
        headers,
        lambda app: request_deploy(cap.deploy_app, app, image),
        lambda app: rollout.main(CHECK_URL, revision, headers[app]) == 0,
    )
    if stuck:
        print(f"::error::Rollout did not finish for: {', '.join(stuck)}.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:3]))
