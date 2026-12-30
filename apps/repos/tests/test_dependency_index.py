import pytest
from django.utils import timezone

from apps.repos import services
from apps.repos.models import RepositoryDependency
from apps.repos.stack_detection import detect_repository_stack


def scan(files):
    return detect_repository_stack(
        [{"path": path, "type": "blob"} for path in files],
        fetch_file_text=lambda item: files[item["path"]],
    )


def sync(files):
    return services._upsert_repository_metadata(
        {"full_name": "demo/app", "default_branch": "main"},
        synced_at=timezone.now(),
        stack_detection=scan(files),
    )


@pytest.mark.django_db
def test_reverse_index(monkeypatch):
    files = {
        "requirements.txt": "my_pkg==1\n" + "\n".join(f"a{i}" for i in range(310)),
        "pyproject.toml": '[project]\ndependencies=["My.Pkg[extra]"]',
        "Cargo.toml": '[dependencies]\nalias={package="my-pkg",version="1"}',
        "Cargo.lock": '[[package]]\nname="my-pkg"\n[[package]]\nname="other"',
    }
    repo = sync(files)
    sync(files)
    rows = RepositoryDependency.objects.filter(repository=repo)
    assert rows.count() == 313
    assert set(rows.filter(name="my-pkg").values_list("ecosystem", "declared")) == {
        ("python", True),
        ("rust", True),
    }
    assert not rows.get(name="other").declared
    sync({"Cargo.toml": "[broken"})
    assert rows.filter(name="my-pkg", ecosystem="rust").exists()
    monkeypatch.setattr(services, "fetch_repository_stack_detection", lambda *a, **k: scan({}))
    services.sync_repository_stack_detection(repo)
    assert not rows.exists()


@pytest.mark.django_db
def test_evidence_changes_and_failed_refresh():
    lock = {"Cargo.lock": '[[package]]\nname="serde"'}
    repo = sync(lock)
    assert not repo.dependencies.get().declared
    sync({**lock, "Cargo.toml": '[dependencies]\nserde="1"'})
    assert repo.dependencies.get().declared
    services._upsert_repository_metadata(
        {"full_name": "demo/app"},
        synced_at=timezone.now(),
        stack_detection={"ok": False, "error": "timeout"},
    )
    assert repo.dependencies.get().declared
    sync(lock)
    assert not repo.dependencies.get().declared
    sync({})
    assert not repo.dependencies.exists()
