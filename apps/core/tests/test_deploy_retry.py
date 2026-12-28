import importlib.util
import sys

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
