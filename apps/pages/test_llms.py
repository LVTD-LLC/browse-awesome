import re

import pytest
from django.template.loader import render_to_string


def test_public_agent_guide(client):
    response = client.get("/llms.txt")
    assert response.status_code == 200
    assert response["Content-Type"].startswith("text/plain")
    guide = response.content.decode()
    assert guide.startswith("# Browse Awesome\n\n> ")
    assert "https://browseawesome.com/mcp" in guide
    assert "OAuth" in guide
    assert "X-API-Key" in guide
    assert "/api/awesome-lists/" in guide


@pytest.mark.django_db
def test_public_agent_guide_page_links_work(client):
    guide = client.get("/llms.txt").content.decode()
    section = guide.split("### Point someone to a page", 1)[1].split("\n## ", 1)[0]
    paths = re.findall(r"\(https://browseawesome\.com(/[^)]*)\)", section)
    assert len(paths) == 7
    for path in paths:
        assert client.get(path).status_code == 200, path


@pytest.mark.parametrize("layout", ["base_landing.html", "base_app.html"])
def test_agent_guide_in_footer(layout):
    html = render_to_string(layout)
    footer = html.split("<footer", 1)[1].split("</footer>", 1)[0]
    assert 'href="/llms.txt"' in footer
