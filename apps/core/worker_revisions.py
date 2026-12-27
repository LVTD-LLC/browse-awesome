"""Which deployed revisions the running background workers belong to.

Workers serve no HTTP, so a rollout that Docker paused halfway is invisible from
outside. Each worker container records its revision under its hostname at start;
django-q reports the hostnames of the clusters that are alive right now.
"""

import socket

from django.conf import settings
from django.core.cache import cache
from django_q.status import Stat

KEEP_SECONDS = 90 * 24 * 60 * 60


def _key(host):
    return f"worker-revision:{host}"


def record_worker_revision():
    cache.set(_key(socket.gethostname()), settings.DEPLOYMENT_REVISION, KEEP_SECONDS)


def running_worker_revisions() -> str:
    """Sorted distinct revisions, for example "abc" or "abc,def"; "none" without workers."""
    revisions = {cache.get(_key(stat.host)) or "unknown" for stat in Stat.get_all()}
    return ",".join(sorted(revisions)) or "none"
