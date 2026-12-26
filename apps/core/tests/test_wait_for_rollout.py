import importlib.util
from pathlib import Path

from django.conf import settings

SCRIPT = Path(settings.BASE_DIR) / "deployment" / "wait_for_rollout.py"
spec = importlib.util.spec_from_file_location("wait_for_rollout", SCRIPT)
rollout = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rollout)


def run(revisions):
    """Answer with each revision in turn."""
    now = [0]
    answers = iter(revisions)

    def sleep(seconds):
        now[0] += seconds

    result = rollout.wait_for_rollout(
        "https://example.com",
        "new",
        fetch=lambda _url: next(answers),
        clock=lambda: now[0],
        sleep=sleep,
    )
    return result, now[0]


def test_passes_once_the_new_revision_answers_every_request():
    result, seconds = run(["old"] * 20 + ["new"] * rollout.CONSECUTIVE)
    assert result is None
    assert seconds < rollout.TIMEOUT_SECONDS


def test_fails_when_old_and_new_containers_keep_sharing_traffic():
    result, seconds = run(["new", "old"] * 5000)
    assert set(result) == {"old"}
    assert seconds >= rollout.TIMEOUT_SECONDS


def test_fails_when_the_old_revision_never_leaves():
    result, _seconds = run(["old"] * 5000)
    assert set(result) == {"old"}
