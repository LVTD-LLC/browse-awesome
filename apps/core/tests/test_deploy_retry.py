import importlib.util
import json
import sys

import pytest
from django.conf import settings

FOLDER = settings.BASE_DIR / "deployment"


def _load(monkeypatch):
    monkeypatch.syspath_prepend(str(FOLDER))
    monkeypatch.delitem(sys.modules, "wait_for_rollout", raising=False)
    spec = importlib.util.spec_from_file_location("deploy_script", FOLDER / "deploy.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _run(monkeypatch, outcomes):
    """outcomes: app -> whether each successive rollout settles."""
    deployed = []
    left = {app: iter(results) for app, results in outcomes.items()}
    stuck = _load(monkeypatch).deploy_until_settled(
        outcomes, deployed.append, lambda app: next(left[app])
    )
    return deployed, stuck


def test_settled_rollouts_are_deployed_once(monkeypatch):
    assert _run(monkeypatch, {"web": [True], "workers": [True]}) == (["web", "workers"], [])


def test_only_the_paused_rollout_is_deployed_again(monkeypatch):
    deployed, stuck = _run(monkeypatch, {"web": [True], "workers": [False, True]})
    assert deployed == ["web", "workers", "workers"]
    assert stuck == []


def test_gives_up_after_three_attempts(monkeypatch):
    deployed, stuck = _run(monkeypatch, {"web": [False] * 3, "workers": [True]})
    assert deployed == ["web", "workers", "web", "web"]
    assert stuck == ["web"]


def test_a_proxy_timeout_page_leaves_the_result_to_the_rollout_check(monkeypatch, capsys):
    calls = []

    def deploy_app(app, image_name):
        calls.append((app, image_name))
        json.loads("<html>504 Gateway Time-out</html>")

    _load(monkeypatch).request_deploy(deploy_app, "web", "image:1")
    assert calls == [("web", "image:1")]
    assert "Checking the rollout" in capsys.readouterr().out


def test_an_error_from_caprover_still_stops_the_deploy(monkeypatch):
    def deploy_app(app, image_name):
        raise RuntimeError("wrong password")

    with pytest.raises(RuntimeError, match="wrong password"):
        _load(monkeypatch).request_deploy(deploy_app, "web", "image:1")
