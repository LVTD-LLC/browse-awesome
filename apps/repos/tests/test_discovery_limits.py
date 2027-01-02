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


@pytest.mark.parametrize("remaining", ["0", "1", "49", "50"])
def test_last_successful_request_stops_next_call(monkeypatch, remaining):
    reset = int(time.time()) + 600
    services.observe_catalog_headers(
        {"X-RateLimit-Remaining": remaining, "X-RateLimit-Reset": str(reset)}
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


def missing_metadata(url, **kwargs):
    raise services.GitHubAPIError("not found", status_code=404)


@pytest.mark.django_db
def test_missing_metadata_backs_off_without_consuming_next_refresh_slot(monkeypatch):
    gone = tasks.Repository.objects.create(
        full_name="a/gone", owner="a", name="gone", url="https://github.com/a/gone"
    )
    tasks.Repository.objects.create(
        full_name="b/live", owner="b", name="live", url="https://github.com/b/live"
    )
    monkeypatch.setattr(services, "fetch_json", missing_metadata)
    result = tasks.refresh_repository_task(gone.pk, gone.full_name)
    assert result["unavailable"]
    gone.refresh_from_db()
    assert gone.last_synced_at is None
    monkeypatch.setattr(tasks, "async_task", lambda *a, **k: "queued")
    monkeypatch.setattr(tasks, "github_rate_limit_remaining", lambda: 100)
    result = tasks.refresh_repositories_task(limit=1, min_rate_limit_remaining=0)
    assert [row["full_name"] for row in result["repositories"]] == ["b/live"]


@pytest.mark.django_db
def test_dead_link_keeps_discovery_backoff_without_marking_list_broken(monkeypatch):
    source = tasks.AwesomeList.objects.create(name="Example", slug="example")
    monkeypatch.setattr(services, "fetch_json", missing_metadata)
    cache.set(f"discovery:list:{source.pk}", ("current", ["a/gone"]))
    tasks.run_discovery_step(source.pk, "current", 0)
    assert cache.get("discovery:failure:a/gone")[0] == 1
    source.refresh_from_db()
    assert source.last_error == ""


def limited_request(*args, **kwargs):
    services.observe_catalog_headers({"Retry-After": "100"}, limited=True)
    raise services.GitHubAPIError("slow down", status_code=429)


@pytest.fixture
def scheduled(monkeypatch):
    calls = []
    monkeypatch.setattr(tasks, "schedule", lambda *a, **kw: calls.append((a, kw)))
    return calls


SCAN = "apps.repos.tasks.sync_awesome_list_task"
DISCOVERY = "apps.repos.tasks.enqueue_missing_repositories_for_awesome_list_task"


@pytest.mark.django_db
def test_first_scan_waits_out_an_active_pause(monkeypatch, scheduled):
    source = tasks.AwesomeList.objects.create(name="Example", slug="example")
    services.observe_catalog_headers({"Retry-After": "100"}, limited=True)
    monkeypatch.setattr(services, "sync_awesome_list", lambda *a, **k: pytest.fail("scanned"))
    assert tasks.sync_awesome_list_task(source.pk) == {"stopped_for_rate_limit": True}
    assert scheduled[0][0] == (SCAN, source.pk, None)
    assert scheduled[0][1]["next_run"].timestamp() >= time.time() + 99
    source.refresh_from_db()
    assert source.last_error == ""


@pytest.mark.django_db
def test_first_scan_retries_when_the_pause_starts_on_the_readme(monkeypatch, scheduled):
    source = tasks.AwesomeList.objects.create(
        name="Example", slug="example", repo_full_name="a/list"
    )
    monkeypatch.setattr(services, "fetch_awesome_readme", limited_request)
    assert tasks.sync_awesome_list_task(source.pk) == {"stopped_for_rate_limit": True}
    assert [call[0] for call in scheduled] == [(SCAN, source.pk, None)]
    source.refresh_from_db()
    assert source.last_error == ""


@pytest.mark.django_db
def test_scan_paused_midway_continues_with_missing_repositories(monkeypatch, scheduled):
    source = tasks.AwesomeList.objects.create(
        name="Example", slug="example", repo_full_name="a/list"
    )
    readme = "\n".join(f"- [x](https://github.com/owner/project-{i})" for i in range(4))
    attempted = []

    def upsert(name, **kwargs):
        attempted.append(name)
        if len(attempted) == 2:
            limited_request()
        return tasks.Repository.objects.create(
            full_name=name, owner="owner", name=name, url=f"https://github.com/{name}"
        )

    monkeypatch.setattr(
        services, "fetch_awesome_readme", lambda *a, **k: (readme, {"full_name": "a/list"})
    )
    monkeypatch.setattr(services, "attach_awesome_list_commit_count", lambda *a, **k: None)
    monkeypatch.setattr(services, "upsert_repository_from_github", upsert)
    result = tasks.sync_awesome_list_task(source.pk)
    assert result["stopped_for_rate_limit"]
    assert (result["synced"], result["failure_count"], len(attempted)) == (1, 0, 2)
    assert [call[0] for call in scheduled] == [(DISCOVERY, source.pk, None)]
    source.refresh_from_db()
    assert source.last_error == ""


@pytest.mark.django_db
def test_scan_still_reports_errors_that_are_not_rate_limits(monkeypatch, scheduled):
    source = tasks.AwesomeList.objects.create(
        name="Example", slug="example", repo_full_name="a/list"
    )

    def broken(*args, **kwargs):
        raise services.GitHubAPIError("boom", status_code=500)

    monkeypatch.setattr(services, "fetch_awesome_readme", broken)
    with pytest.raises(services.GitHubAPIError):
        tasks.sync_awesome_list_task(source.pk)
    assert scheduled == []
    source.refresh_from_db()
    assert source.last_error == "boom"


@pytest.mark.parametrize("resource, remaining", [("core", "51"), ("search", "29"), ("core", "?")])
def test_reserve_only_pauses_low_core_budget(resource, remaining):
    services.observe_catalog_headers(
        {"X-RateLimit-Resource": resource, "X-RateLimit-Remaining": remaining}
    )
    assert services.catalog_pause_until() == 0


def test_readme_reserve_preserves_pause_for_discovery(monkeypatch):
    monkeypatch.setattr(services, "fetch_json", lambda *a, **k: {})
    services.observe_catalog_headers({"X-RateLimit-Remaining": "50"})
    with pytest.raises(services.GitHubAPIError, match="rate limit pause"):
        services.fetch_awesome_readme("example/list")
