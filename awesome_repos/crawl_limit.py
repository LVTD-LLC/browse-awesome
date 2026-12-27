"""Keep request floods on catalog variants from taking the whole site down.

Filter, compare and similar-repository URLs combine into far more pages than the
catalog has repositories. When thousands of addresses crawl them at once, every
request gets its own thread and the web processes stop answering anything. Here
each process renders only a few of those pages at a time; the rest wait briefly,
then get a 503. The homepage, lists, guides and plain /repos/ are never limited.
"""

import asyncio
import re

from asgiref.typing import ASGI3Application

MAX_ACTIVE = 5  # Per web process; below WEB_DB_POOL_SIZE so other pages keep connections.
MAX_WAITING = 40
MAX_WAIT_SECONDS = 3
RETRY_AFTER_SECONDS = 60

VARIANT_PATH = re.compile(
    r"^/(?:repos|lists/[^/]+|tools/compare-github-repositories|tools/similar-github-repositories)/?$"
)
REPOSITORY_PATH = re.compile(r"^/repos/[^/]+/[^/]+/?$")


def is_limited(scope) -> bool:
    if scope["type"] != "http" or scope["method"] not in ("GET", "HEAD"):
        return False
    path = scope["path"]
    if REPOSITORY_PATH.match(path):
        return True
    return bool(scope.get("query_string")) and bool(VARIANT_PATH.match(path))


class CrawlLimiter:
    def __init__(
        self,
        app: ASGI3Application,
        *,
        max_active=MAX_ACTIVE,
        max_waiting=MAX_WAITING,
        max_wait=MAX_WAIT_SECONDS,
    ):
        self.app = app
        self.slots = asyncio.Semaphore(max_active)
        self.max_waiting = max_waiting
        self.max_wait = max_wait
        self.waiting = 0

    async def __call__(self, scope, receive, send):
        if not is_limited(scope):
            await self.app(scope, receive, send)
            return
        if not await self._acquire():
            await self._send_busy(scope, send)
            return
        try:
            await self.app(scope, receive, send)
        finally:
            self.slots.release()

    async def _acquire(self) -> bool:
        if self.slots.locked() and self.waiting >= self.max_waiting:
            return False
        self.waiting += 1
        try:
            async with asyncio.timeout(self.max_wait):
                return await self.slots.acquire()
        except TimeoutError:
            return False
        finally:
            self.waiting -= 1

    async def _send_busy(self, scope, send):
        body = b"Browse Awesome is handling too many requests. Try again in a minute.\n"
        await send(
            {
                "type": "http.response.start",
                "status": 503,
                "headers": [
                    (b"content-type", b"text/plain; charset=utf-8"),
                    (b"content-length", str(len(body)).encode()),
                    (b"retry-after", str(RETRY_AFTER_SECONDS).encode()),
                    (b"cache-control", b"no-store"),
                    (b"x-robots-tag", b"noindex"),
                ],
            }
        )
        content = b"" if scope["method"] == "HEAD" else body
        await send({"type": "http.response.body", "body": content})
