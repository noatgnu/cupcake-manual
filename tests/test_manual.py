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


def _write_tutorial_dist(dist_root, target, tutorials, token_fallbacks):
    tutorials_dir = dist_root / target / "tutorials"
    tutorials_dir.mkdir(parents=True, exist_ok=True)
    (tutorials_dir / "index.json").write_text(json.dumps({
        "version": 2,
        "target": target,
        "language": "en",
        "languages": ["en"],
        "tutorials": [item["id"] for item in tutorials],
        "seedVersion": 1,
        "seedSHA256": "0" * 64,
        "tokenFallbacks": token_fallbacks,
    }), encoding="utf-8")
    for item in tutorials:
        (tutorials_dir / f"{item['id']}.json").write_text(json.dumps(item), encoding="utf-8")


def test_tutorials_render_per_target_from_built_dist_using_token_fallbacks(project, tmp_path):
    _, pages, out = project
    write(
        pages,
        "tutorials",
        "Title: Tutorials\nOrder: 11\nSummary: Practice tutorials.\n\n"
        "## Open a tutorial\n\nOpen Settings.\n\n"
        "## Topics covered\n\nStatic placeholder.\n\n"
        "## Finish\n\nDone.\n",
    )
    dist = tmp_path / "tutorials-dist"
    _write_tutorial_dist(
        dist,
        "ios",
        [
            {
                "id": "rich-media-notes",
                "version": 2,
                "language": "en",
                "title": "Sketches and media notes",
                "summary": "Transcribe with {{transcription.engines}}.",
                "topic": "Sessions",
                "estimatedMinutes": 4,
                "steps": [
                    {
                        "id": "overview",
                        "title": "Offline transcription",
                        "body": "Transcribe locally with {{transcription.engines}}. {{transcription.modelsHint}}",
                        "completion": {"kind": "manual"},
                    }
                ],
            }
        ],
        {
            "transcription.engines": "Apple Speech and Whisper",
            "transcription.modelsHint": "Download a WhisperKit model in Settings or use Apple Speech.",
        },
    )

    assert main([
        "--app", "test-app",
        "--title", "Test manual",
        "--tutorials", str(dist),
        "--tutorial-target", "ios",
        "--out", str(out),
    ]) == 0

    tutorials_html = (out / "tutorials.html").read_text(encoding="utf-8")
    assert "Static placeholder." not in tutorials_html
    assert "Sketches and media notes" in tutorials_html
    assert "Apple Speech and Whisper" in tutorials_html
    assert "{{" not in tutorials_html
    assert 'href="./tutorial-rich-media-notes.html"' in tutorials_html or 'href="tutorial-rich-media-notes.html"' in tutorials_html

    detail_html = (out / "tutorial-rich-media-notes.html").read_text(encoding="utf-8")
    assert "Download a WhisperKit model in Settings or use Apple Speech." in detail_html
    assert "{{" not in detail_html
    navigation = tutorials_html.split('aria-label="Manual pages"')[1].split("</nav>")[0]
    assert "tutorials.html" in navigation and "tutorial-rich-media-notes.html" not in navigation
    assert "Apple Speech and Whisper" in (out / "search-index.js").read_text(encoding="utf-8")

    assert main(["--app", "test-app", "--title", "Test manual", "--out", str(out)]) == 0
    assert "Static placeholder." in (out / "tutorials.html").read_text(encoding="utf-8")
    assert not (out / "tutorial-rich-media-notes.html").exists()


def test_tutorials_render_source_repo_and_secondary_target_differences(tmp_path):
    from manual.tutorials import load_tutorials

    repo = tmp_path / "cupcake-tutorials"
    (repo / "contract").mkdir(parents=True)
    (repo / "content" / "tutorials").mkdir(parents=True)
    (repo / "contract" / "targets.json").write_text(json.dumps({
        "version": 2,
        "platforms": ["android", "windows"],
        "targets": {
            "android-play": {
                "platform": "android",
                "description": "Play",
                "capabilities": {"watch": True, "feature.benchMode": True},
            },
            "android-foss": {
                "platform": "android",
                "description": "FOSS",
                "capabilities": {"watch": False, "feature.benchMode": True},
            },
            "windows": {
                "platform": "windows",
                "description": "Windows",
                "capabilities": {"watch": False, "feature.benchMode": False},
            },
        },
    }), encoding="utf-8")
    (repo / "contract" / "capabilities.json").write_text(json.dumps({
        "version": 2,
        "capabilities": {
            "watch": {"kind": "static", "description": "Watch"},
            "feature.benchMode": {"kind": "static", "description": "Bench Mode"},
        },
        "tokens": {
            "transcription.engines": {
                "valueKind": "list",
                "description": "Engines",
                "example": "Whisper",
                "fallback": {
                    "android-play": "Whisper and on-device speech recognition",
                    "android-foss": "Whisper and on-device speech recognition",
                    "windows": "on-device speech recognition",
                },
            }
        },
    }), encoding="utf-8")
    (repo / "content" / "tutorials" / "order.json").write_text(json.dumps(["bench-mode"]), encoding="utf-8")
    (repo / "content" / "tutorials" / "bench-mode.json").write_text(json.dumps({
        "id": "bench-mode",
        "version": 2,
        "title": "Bench Mode",
        "summary": "Hands-free bench steps.",
        "topic": "Bench Mode",
        "estimatedMinutes": 5,
        "requires": "feature.benchMode",
        "steps": [
            {
                "id": "wearables",
                "title": "Sensors and wearables",
                "body": "Use Wear OS and {{transcription.engines}}.",
                "variants": [
                    {
                        "id": "no-watch",
                        "when": {"not": "watch"},
                        "title": "Sensors",
                        "body": "Use {{transcription.engines}} without a watch.",
                    }
                ],
                "completion": {"kind": "manual"},
            }
        ],
    }), encoding="utf-8")

    android = load_tutorials(repo, "android-play", extra_targets=("android-foss",))
    assert len(android) == 1
    step = android[0].steps[0]
    assert step.body == "Use Wear OS and Whisper and on-device speech recognition."
    assert step.variant_notes == [
        ("android-foss", "Sensors", "Use Whisper and on-device speech recognition without a watch.")
    ]

    windows = load_tutorials(repo, "windows")
    assert windows == []


def test_source_repo_prefers_content_over_stale_dist(tmp_path):
    from manual.tutorials import load_tutorials

    repo = tmp_path / "cupcake-tutorials"
    (repo / "contract").mkdir(parents=True)
    (repo / "content" / "tutorials").mkdir(parents=True)
    (repo / "contract" / "targets.json").write_text(json.dumps({
        "version": 2,
        "platforms": ["android"],
        "targets": {
            "android-foss": {
                "platform": "android",
                "description": "FOSS",
                "capabilities": {"translation.onDevice": True},
            },
        },
    }), encoding="utf-8")
    (repo / "contract" / "capabilities.json").write_text(json.dumps({
        "version": 2,
        "capabilities": {
            "translation.onDevice": {"kind": "static", "description": "Translation"},
        },
        "tokens": {},
    }), encoding="utf-8")
    (repo / "content" / "tutorials" / "order.json").write_text(json.dumps(["notes"]), encoding="utf-8")
    (repo / "content" / "tutorials" / "notes.json").write_text(json.dumps({
        "id": "notes",
        "version": 2,
        "title": "Notes",
        "summary": "Current summary.",
        "topic": "Sessions",
        "estimatedMinutes": 2,
        "steps": [
            {
                "id": "s1",
                "title": "Step",
                "body": "Fresh source wording.",
                "completion": {"kind": "manual"},
            }
        ],
    }), encoding="utf-8")

    _write_tutorial_dist(
        repo / "dist",
        "android-foss",
        [
            {
                "id": "notes",
                "version": 1,
                "language": "en",
                "title": "Notes",
                "summary": "Stale summary.",
                "topic": "Sessions",
                "estimatedMinutes": 2,
                "steps": [
                    {
                        "id": "s1",
                        "title": "Step",
                        "body": "Stale dist wording.",
                        "completion": {"kind": "manual"},
                    }
                ],
            }
        ],
        {},
    )

    from_repo = load_tutorials(repo, "android-foss")
    assert from_repo[0].steps[0].body == "Fresh source wording."

    from_dist = load_tutorials(repo / "dist", "android-foss")
    assert from_dist[0].steps[0].body == "Stale dist wording."


def test_python_resolver_matches_cupcake_tutorials_v2_conformance_fixtures():
    import os
    from manual.tutorials import resolve_at_runtime, resolve_for_target

    candidates = []
    if os.environ.get("CUPCAKE_TUTORIALS_REPO"):
        candidates.append(Path(os.environ["CUPCAKE_TUTORIALS_REPO"]))
    candidates += [ROOT / "cupcake-tutorials", ROOT.parent / "cupcake-tutorials"]
    repo = next((p for p in candidates if (p / "fixtures" / "v2" / "manifest.json").is_file()), None)
    if repo is None:
        pytest.skip("cupcake-tutorials checkout not present")

    targets = json.loads((repo / "contract" / "targets.json").read_text(encoding="utf-8"))["targets"]
    capabilities = json.loads((repo / "contract" / "capabilities.json").read_text(encoding="utf-8"))["capabilities"]
    manifest = json.loads((repo / "fixtures" / "v2" / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["version"] == 2
    assert manifest["cases"]

    for case in manifest["cases"]:
        source = json.loads((repo / "fixtures" / "v2" / case["tutorialFile"]).read_text(encoding="utf-8"))
        target_id = case["target"]
        target_def = targets[target_id]
        runtime_caps = case["runtimeCapabilities"]
        expected = case["expected"]

        direct = resolve_at_runtime(source, target_id, target_def, capabilities, runtime_caps)
        assert direct == expected, f"direct mismatch for {case['id']}"

        built = resolve_for_target(source, target_id, target_def, capabilities)
        two_stage = (
            None
            if built is None
            else resolve_at_runtime(built, target_id, target_def, capabilities, runtime_caps)
        )
        assert two_stage == expected, f"two-stage mismatch for {case['id']}"
