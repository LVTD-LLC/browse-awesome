from types import SimpleNamespace

from django.core.cache import cache
from django.core.management import call_command
from django.urls import reverse

from apps.core import worker_revisions


def _run_worker(monkeypatch, settings, host, revision):
    settings.DEPLOYMENT_REVISION = revision
    monkeypatch.setattr(worker_revisions.socket, "gethostname", lambda: host)
    call_command("record_worker_revision")


def _alive(monkeypatch, *hosts):
    stats = [SimpleNamespace(host=host) for host in hosts]
    monkeypatch.setattr(worker_revisions.Stat, "get_all", lambda: stats)


def test_deploy_check_header_lists_every_running_worker_revision(client, monkeypatch, settings):
    cache.clear()
    _run_worker(monkeypatch, settings, "old-host", "old")
    _run_worker(monkeypatch, settings, "new-host", "new")
    url = reverse("indexnow_key")

    _alive(monkeypatch, "old-host", "new-host")
    assert client.get(url, {"workers": "1"}).headers["X-Worker-Revisions"] == "new,old"
    _alive(monkeypatch, "new-host")
    assert client.get(url, {"workers": "1"}).headers["X-Worker-Revisions"] == "new"
    _alive(monkeypatch, "new-host", "never-recorded")
    assert client.get(url, {"workers": "1"}).headers["X-Worker-Revisions"] == "new,unknown"
    _alive(monkeypatch)
    assert client.get(url, {"workers": "1"}).headers["X-Worker-Revisions"] == "none"


def test_plain_key_request_does_not_look_up_workers(client, monkeypatch):
    def fail():
        raise AssertionError("worker lookup on a plain key request")

    monkeypatch.setattr(worker_revisions.Stat, "get_all", fail)
    assert "X-Worker-Revisions" not in client.get(reverse("indexnow_key")).headers
