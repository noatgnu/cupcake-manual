"""Markdown extension turning ![description](shot:<folder>/<name>) into a captioned figure of that screenshot."""

import html
import json
import os
import re
from pathlib import Path

from markdown.extensions import Extension
from markdown.preprocessors import Preprocessor

SHOT = re.compile(r"!\[([^\]]*)\]\(shot:([A-Za-z0-9_./-]+)\)")
STATE = {"shots": None, "label": None, "used": set(), "missing": set()}


def shot_file(name):
    return name.replace("/", "--") + ".webp"


def manifest():
    """The screenshots the client tests wrote, by folder/name, read once per build from MANUAL_SCREENSHOTS."""
    if STATE["shots"] is None:
        folder = os.environ.get("MANUAL_SCREENSHOTS", "")
        manifest_file = Path(folder) / "manifest.json" if folder else None
        data = json.loads(manifest_file.read_text()) if manifest_file and manifest_file.is_file() else {}
        STATE["shots"] = {shot["file"].removesuffix(".png"): shot for shot in data.get("screenshots", [])}
        STATE["label"] = data.get("label")
    return STATE["shots"]


def reset():
    STATE.update(shots=None, label=None, used=set(), missing=set())


class ShotPreprocessor(Preprocessor):
    """Replace each screenshot reference with its figure, in place, so it stays inside the list item it belongs to."""

    def run(self, lines):
        shots = manifest()

        def figure(match):
            alt, name = match.group(1).strip(), match.group(2)
            if name not in shots:
                STATE["missing"].add(name)
                return ""
            STATE["used"].add(name)
            caption = alt or shots[name]["caption"]
            zoom_label = f"{caption.rstrip('.')}. Click to zoom."
            return self.md.htmlStash.store(
                f'<figure class="shot"><img src="img/{shot_file(name)}" alt="{html.escape(caption, quote=True)}"'
                f' loading="lazy" tabindex="0" role="button"'
                f' aria-label="{html.escape(zoom_label, quote=True)}"><figcaption>{html.escape(caption)}</figcaption></figure>'
            )

        return [SHOT.sub(figure, line) for line in lines]


class ShotExtension(Extension):
    def extendMarkdown(self, md):
        md.preprocessors.register(ShotPreprocessor(md), "cupcake_shots", 30)
