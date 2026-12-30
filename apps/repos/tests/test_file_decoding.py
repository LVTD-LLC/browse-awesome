import base64
import codecs
import io
from contextlib import nullcontext

import pytest

from apps.repos import services
from apps.repos.models import Repository

REQUIREMENTS = "fastapi==0.110.0\r\nlangchain==0.2.1\r\n"


@pytest.mark.parametrize(
    "content",
    [
        REQUIREMENTS.encode(),
        codecs.BOM_UTF8 + REQUIREMENTS.encode(),
        codecs.BOM_UTF16_LE + REQUIREMENTS.encode("utf-16-le"),
        codecs.BOM_UTF16_BE + REQUIREMENTS.encode("utf-16-be"),
        REQUIREMENTS.encode("utf-16-le"),
    ],
    ids=["utf-8", "utf-8-bom", "utf-16-le", "utf-16-be", "utf-16-no-bom"],
)
def test_decode_github_text_reads_common_encodings(content):
    assert services.decode_github_text(content) == REQUIREMENTS


def test_decode_github_text_survives_invalid_bytes():
    assert services.decode_github_text(b"caf\xe9\x00") == "caf\ufffd"
    assert "\x00" not in services.decode_github_text(codecs.BOM_UTF16_LE + b"a\x00b")


def test_fetch_text_decodes_utf16(monkeypatch):
    body = io.BytesIO(codecs.BOM_UTF16_LE + "# Título".encode("utf-16-le"))
    monkeypatch.setattr(services, "_github_response", lambda *a, **k: nullcontext(body))
    assert services.fetch_text("https://raw.githubusercontent.com/a/b/README.md") == "# Título"


@pytest.mark.django_db
def test_repository_with_utf16_requirements_is_saved_with_its_dependencies(monkeypatch):
    def fake_fetch_json(url, **kwargs):
        text = codecs.BOM_UTF16_LE + REQUIREMENTS.encode("utf-16-le")
        content = base64.b64encode(text).decode()
        if url.endswith("/repos/a/b"):
            return {"full_name": "a/b", "name": "b", "default_branch": "main"}
        return {
            "encoding": "base64",
            "content": content,
            "size": len(text),
            "path": "README.md",
        }

    tree = [{"path": "requirements.txt", "type": "blob", "size": 80, "url": "https://blob"}]
    monkeypatch.setattr(services, "fetch_json", fake_fetch_json)
    monkeypatch.setattr(services, "fetch_repository_tree_items", lambda *a, **k: tree)
    monkeypatch.setattr(
        services, "fetch_github_commit_count_and_first_commit_at", lambda *a, **k: (1, None)
    )
    monkeypatch.setattr(services, "repository_tagging_configured", lambda: False)
    monkeypatch.setattr(services, "repository_embeddings_configured", lambda: False)

    services.upsert_repository_from_github("a/b")

    repo = Repository.objects.get(full_name="a/b")
    assert repo.readme == REQUIREMENTS
    assert repo.dependency_files[0]["dependencies"] == ["fastapi", "langchain"]
