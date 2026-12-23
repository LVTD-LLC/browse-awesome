import time
from urllib.error import HTTPError

import pytest
from django.core.cache import cache

from apps.repos import services, tasks


@pytest.fixture(autouse=True)
def isolated_cache():
    cache.clear()
    yield
    cache.clear()


def test_pause_shared_but_not_applied_to_personal_imports(monkeypatch):
    monkeypatch.setenv("GITHUB_TOKEN", "app")
    calls = []

    def exhausted(request, **kwargs):
        calls.append(request.get_header("Authorization"))
        raise HTTPError(request.full_url, 429, "slow down", {"Retry-After": "120"}, None)

    monkeypatch.setattr(services, "urlopen", exhausted)
    for token in [None, "app", "personal"]:
        with pytest.raises(services.GitHubAPIError):
            services.fetch_json("https://api.github.com/repos/a/b", token=token)
    assert calls == ["Bearer app", "Bearer personal"]
    assert services.catalog_pause_until() >= int(time.time()) + 118


def test_last_successful_request_stops_next_call(monkeypatch):
    reset = int(time.time()) + 600
    services.observe_catalog_headers(
        {"X-RateLimit-Remaining": "0", "X-RateLimit-Reset": str(reset)}
    )
    monkeypatch.setattr(services, "urlopen", lambda *a, **k: pytest.fail("over quota"))
    with pytest.raises(services.GitHubAPIError):
        services.fetch_json("https://api.github.com/repos/a/b")
    assert services.catalog_pause_until() >= reset


def test_discovery_backoff():
    assert tasks.discovery_delay(1) == 86400
    assert tasks.discovery_delay(2) == 172800
    assert tasks.discovery_delay(100) == 30 * 86400


def test_backlog_keeps_moving_and_skips_failed_names(monkeypatch):
    names = [f"owner/project-{i}" for i in range(260)]
    cache.set("discovery:list:1", ("current", names))
    queued = []
    attempted = []

    def add(pk, name):
        attempted.append(name)
        if name == names[0]:
            raise RuntimeError("gone")

    monkeypatch.setattr(tasks, "add_missing_repository_to_awesome_list_task", add)
    monkeypatch.setattr(tasks, "async_task", lambda func, *args: queued.append(args))
    tasks.run_discovery_step(1, "obsolete", 0)
    tasks.run_discovery_step(1, "current", 0)
    for args in queued:
        tasks.run_discovery_step(*args)
    assert attempted == names
    tasks.run_discovery_step(1, "current", 0)
    assert attempted[-1] == names[1]


def test_pause_resumes_same_item_without_counting_a_failure(monkeypatch):
    cache.set("discovery:list:1", ("current", ["a/b"]))
    scheduled = []

    def limited(*args):
        services.observe_catalog_headers({"Retry-After": "100"}, limited=True)
        raise services.GitHubAPIError("slow down", status_code=429)

    monkeypatch.setattr(tasks, "add_missing_repository_to_awesome_list_task", limited)
    monkeypatch.setattr(tasks, "schedule", lambda *a, **kw: scheduled.append((a, kw)))
    tasks.run_discovery_step(1, "current", 0)
    assert scheduled[0][0] == (tasks.DISCOVERY_STEP, 1, "current", 0)
    assert scheduled[0][1]["next_run"].timestamp() >= time.time() + 99
    assert cache.get("discovery:failure:a/b") is None
