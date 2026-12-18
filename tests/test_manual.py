"""Building a manual with Pelican: screenshots become captioned WebP figures, broken links and missing screenshots
stop the build, and the screen-to-page map and offline search index are written."""

import json
import shutil
from pathlib import Path

import pytest
from PIL import Image

from manual.__main__ import main

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture
def project(tmp_path, monkeypatch):
    shots = tmp_path / "shots"
    for name in ("screens/01-instances", "steps-backup/1-instance"):
        (shots / name).parent.mkdir(parents=True, exist_ok=True)
        image = Image.new("RGB", (1600, 900), "white")
        image.paste((30, 40, 50), (0, 0, 1600, 300))
        image.save(shots / f"{name}.png")
    (shots / "manifest.json").write_text(json.dumps({"label": "0.0.40", "screenshots": [
        {"file": "screens/01-instances.png", "caption": "The Instances page.", "name": "01-instances", "lineup": "screens"},
        {"file": "steps-backup/1-instance.png", "caption": "Back up now.", "name": "1-instance", "lineup": "steps-backup"},
    ]}))
    pages = ROOT / "content" / "test-app" / "pages"
    pages.mkdir(parents=True)
    yield shots, pages, tmp_path / "out"
    shutil.rmtree(ROOT / "content" / "test-app")


def write(pages, name, text):
    (pages / f"{name}.md").write_text(text)


def build(shots, out):
    return main(["--app", "test-app", "--title", "Test manual", "--screenshots", str(shots), "--out", str(out),
                 "--archive", str(out.parent / "site.tar.gz")])


def test_a_manual_is_built_with_figures_links_screens_and_search(project):
    shots, pages, out = project
    write(pages, "instances", "Title: Instances\nOrder: 01\nSummary: All of them.\nScreens: dashboard:index, "
          "dashboard:instance_detail\n\n![](shot:screens/01-instances)\n\nSee [backups]({filename}backups.md).\n")
    write(pages, "backups", "Title: Backups\nOrder: 02\nSummary: Keep copies.\nScreens: dashboard:instance_detail\n\n"
          "Back up <script>x</script> often.\n\n![Choose it](shot:steps-backup/1-instance)\n")
    assert build(shots, out) == 0
    page = (out / "instances.html").read_text()
    assert 'src="img/screens--01-instances.webp"' in page and "<figcaption>The Instances page.</figcaption>" in page
    assert 'href="./backups.html"' in page or 'href="backups.html"' in page
    assert Image.open(out / "img" / "screens--01-instances.webp").format == "WEBP"
    trimmed = Image.open(out / "img" / "screens--01-instances.webp")
    assert trimmed.width == 1400 and trimmed.height == round((300 + 24) * 1400 / 1600)
    screens = json.loads((out / "screens.json").read_text())
    assert screens["screens"] == {"dashboard:index": "instances.html", "dashboard:instance_detail": "instances.html"}
    assert screens["screenshots_label"] == "0.0.40"
    index = (out / "search-index.js").read_text()
    assert index.startswith("window.MANUAL_INDEX = ") and "Keep copies." in index
    assert [p.name for p in (out.parent).glob("site.tar.gz")]


def test_a_missing_screenshot_stops_the_build(project):
    shots, pages, out = project
    write(pages, "instances", "Title: Instances\nOrder: 01\n\n![](shot:screens/02-gone)\n")
    assert build(shots, out) != 0


def test_a_broken_link_stops_the_build(project):
    shots, pages, out = project
    write(pages, "instances", "Title: Instances\nOrder: 01\n\n[gone]({filename}nowhere.md)\n")
    assert build(shots, out) != 0


def test_screenshots_between_numbered_steps_keep_them_in_one_list(project):
    shots, pages, out = project
    write(pages, "instances", "Title: Instances\nOrder: 01\n\n1. Open the instances.\n\n    ![](shot:screens/01-instances)\n\n"
          "2. Back one up.\n\n    ![](shot:steps-backup/1-instance)\n\n3. Wait for it to finish.\n")
    assert build(shots, out) == 0
    article = (out / "instances.html").read_text().split('<article class="manual">')[1].split("</article>")[0]
    assert article.count("<ol>") == 1 and article.count("<li>") == 3, article
    assert article.count('<figure class="shot">') == 2 and "<p><figure" not in article


def test_a_manual_without_screenshots_builds_with_highlighted_code(project):
    _, pages, out = project
    write(pages, "releasing", "Title: Releasing\nOrder: 01\n\n```bash\npoetry run python manage.py test ccv.tests\n```\n\n"
          "1. Build it:\n\n    ```bash\n    npx ng build @noatgnu/cupcake-vanilla\n    ```\n\n2. Publish it.\n")
    assert main(["--app", "test-app", "--title", "Test manual", "--out", str(out)]) == 0
    article = (out / "releasing.html").read_text().split('<article class="manual">')[1].split("</article>")[0]
    assert article.count('<div class="highlight">') == 2 and '<span class="' in article, article
    assert "<p><code>bash" not in article and article.count("<li>") == 2
    write(pages, "releasing", "Title: Releasing\nOrder: 01\n\n![](shot:screens/01-instances)\n")
    assert main(["--app", "test-app", "--title", "Test manual", "--out", str(out)]) != 0


SCHEMA = """
openapi: 3.0.3
info: {title: CUPCAKE API, version: '1', description: REST API of the CUPCAKE backend.}
paths:
  /api/v1/metadata-tables/{id}/remove_samples/:
    post:
      tags: [metadata-tables]
      description: Remove the chosen samples from the table.
      parameters: [{name: id, in: path, required: true, schema: {type: integer}}]
      requestBody: {content: {application/json: {schema: {$ref: '#/components/schemas/RemoveSamplesRequest'}}}}
      responses:
        '200': {content: {application/json: {schema: {$ref: '#/components/schemas/SamplesRemoved'}}}, description: ''}
components:
  schemas:
    RemoveSamplesRequest:
      type: object
      required: [sample_indices]
      properties: {sample_indices: {type: array, items: {type: integer}, description: 1-based indices}}
    SamplesRemoved:
      type: object
      properties: {new_sample_count: {type: integer}}
  securitySchemes: {jwtAuth: {type: http, scheme: bearer, bearerFormat: JWT}}
"""


def test_the_api_reference_is_written_from_the_openapi_schema(project, tmp_path):
    _, pages, out = project
    write(pages, "about", "Title: About\nOrder: 01\n\nThe developer manual.\n")
    schema = tmp_path / "openapi.yaml"
    schema.write_text(SCHEMA)
    assert main(["--app", "test-app", "--title", "Test manual", "--openapi", str(schema), "--out", str(out)]) == 0
    index = (out / "api-reference.html").read_text()
    assert 'href="./api-metadata-tables.html"' in index or 'href="api-metadata-tables.html"' in index
    tag = (out / "api-metadata-tables.html").read_text()
    assert "POST /api/v1/metadata-tables/{id}/remove_samples/" in tag and "sample_indices" in tag
    navigation = index.split('aria-label="Manual pages"')[1].split("</nav>")[0]
    assert "api-reference.html" in navigation and "api-metadata-tables.html" not in navigation
    assert "remove_samples" in (out / "search-index.js").read_text()


def test_a_manual_linking_to_the_api_reference_builds_without_a_schema(project, tmp_path):
    _, pages, out = project
    write(pages, "api", "Title: Using the API\nOrder: 01\n\nSee the [API reference]({filename}api-reference.md).\n")
    (pages / "api").mkdir()
    write(pages / "api", "old", "Title: API: old\nSlug: api-old\nOrder: 22\nStatus: hidden\n\nOld.\n")
    assert main(["--app", "test-app", "--title", "Test manual", "--out", str(out)]) == 0
    assert "had no OpenAPI schema" in (out / "api-reference.html").read_text()
    assert not (out / "api-old.html").exists()


def test_sections_show_which_apps_can_use_them(project, monkeypatch):
    shots, pages, out = project
    monkeypatch.setenv("MANUAL_PLATFORMS", "web,desktop")
    write(pages, "sessions", "Title: Sessions\nOrder: 01\n\n## Starting\n\nStart one.\n\n"
          "## Live sessions {: apps=\"web\" }\n\nCall the others.\n")
    write(pages, "desktop", "Title: Desktop\nOrder: 02\nApps: desktop\n\n## Quitting\n\nQuit it.\n")
    assert build(shots, out) == 0
    page = (out / "sessions.html").read_text()
    assert 'Starting <span class="apps" role="img" aria-label="Available in: Web, Desktop app">' in page
    assert 'Live sessions <span class="apps" role="img" aria-label="Available in: Web">' in page
    assert 'apps="web"' not in page
    desktop = (out / "desktop.html").read_text()
    assert 'Quitting <span class="apps" role="img" aria-label="Available in: Desktop app">' in desktop
    assert desktop.count('aria-label="Available in: Desktop app"') >= 3
    assert "Each section is marked with where it applies" in (out / "index.html").read_text()
    assert "Available in" not in (out / "search-index.js").read_text()


def test_manuals_without_apps_have_no_icons(project):
    shots, pages, out = project
    write(pages, "sessions", "Title: Sessions\nOrder: 01\n\n## Starting\n\nStart one.\n")
    assert build(shots, out) == 0
    assert 'class="apps"' not in (out / "sessions.html").read_text()
    assert "Each section is marked" not in (out / "index.html").read_text()


@pytest.mark.parametrize("text", [
    "Title: Sessions\nOrder: 01\nApps: phone\n\n## Starting\n\nStart one.\n",
    "Title: Sessions\nOrder: 01\nApps: desktop\n\n## Starting {: apps=\"web\" }\n\nStart one.\n",
])
def test_apps_that_do_not_fit_stop_the_build(project, monkeypatch, text):
    shots, pages, out = project
    monkeypatch.setenv("MANUAL_PLATFORMS", "web,desktop")
    write(pages, "sessions", text)
    assert build(shots, out) != 0
