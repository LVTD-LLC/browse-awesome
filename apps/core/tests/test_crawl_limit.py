import asyncio

import pytest

from awesome_repos.crawl_limit import CrawlLimiter, is_limited


def scope(path, query=b"", method="GET"):
    return {"type": "http", "method": method, "path": path, "query_string": query}


@pytest.mark.parametrize(
    ("path", "query", "limited"),
    [
        ("/tools/compare-github-repositories/", b"first=a/b&second=c/d", True),
        ("/tools/similar-github-repositories", b"repo=a/b", True),
        ("/repos/", b"topic=video-editing", True),
        ("/lists/awesome-go/", b"page=2", True),
        ("/repos/psf/requests/", b"", True),
        ("/", b"utm_source=chatgpt.com", False),
        ("/repos/", b"", False),
        ("/lists/", b"q=go", False),
        ("/lists/awesome-go/", b"", False),
        ("/tools/compare-github-repositories/", b"", False),
        ("/repos/psf/requests/updates/", b"", False),
        ("/api/repositories", b"q=go", False),
    ],
)
def test_only_combinable_catalog_pages_are_limited(path, query, limited):
    assert is_limited(scope(path, query)) is limited


def test_posts_are_not_limited():
    assert not is_limited(scope("/repos/psf/requests/", method="POST"))


async def _request(limiter, request_scope):
    sent = []

    async def receive():
        return {"type": "http.request", "body": b"", "more_body": False}

    async def send(message):
        sent.append(message)

    await limiter(request_scope, receive, send)
    return sent


def test_flood_gets_503_while_other_pages_still_answer():
    async def scenario():
        release = asyncio.Event()

        async def app(request_scope, receive, send):
            if is_limited(request_scope):
                await release.wait()
            await send({"type": "http.response.start", "status": 200, "headers": []})

        limiter = CrawlLimiter(app, max_active=2, max_waiting=1, max_wait=0.05)
        crawled = scope("/repos/", b"topic=go")
        active = [asyncio.create_task(_request(limiter, crawled)) for _ in range(2)]
        await asyncio.sleep(0)
        waited, refused = await asyncio.gather(
            _request(limiter, crawled), _request(limiter, crawled)
        )
        home = await _request(limiter, scope("/"))
        release.set()
        finished = await asyncio.gather(*active)
        after = await _request(limiter, crawled)
        return waited, refused, home, finished, after

    waited, refused, home, finished, after = asyncio.run(scenario())
    for response in (waited, refused):
        assert response[0]["status"] == 503
        assert dict(response[0]["headers"])[b"retry-after"] == b"60"
        assert b"too many requests" in response[1]["body"]
    assert home[0]["status"] == 200
    assert [response[0]["status"] for response in finished] == [200, 200]
    assert after[0]["status"] == 200


def test_slot_is_released_when_the_app_fails():
    async def scenario():
        async def app(request_scope, receive, send):
            raise RuntimeError("view failed")

        limiter = CrawlLimiter(app, max_active=1, max_wait=0.01)
        for _ in range(3):
            with pytest.raises(RuntimeError):
                await _request(limiter, scope("/repos/", b"topic=go"))

    asyncio.run(scenario())
