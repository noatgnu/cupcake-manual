import os
from pathlib import Path

from markdown.extensions import Extension
from markdown.preprocessors import Preprocessor


class TutorialCatalogPreprocessor(Preprocessor):
    def run(self, lines):
        catalog_path = os.environ.get("MANUAL_TUTORIALS_CATALOG", "")
        if not catalog_path:
            return lines
        path = Path(catalog_path)
        if not path.is_file():
            return lines
        start = next((idx for idx, line in enumerate(lines) if line.strip() == "## Topics covered"), None)
        if start is None:
            return lines
        end = len(lines)
        for idx in range(start + 1, len(lines)):
            if lines[idx].startswith("## "):
                end = idx
                break
        replacement = path.read_text(encoding="utf-8").splitlines()
        return lines[:start] + replacement + [""] + lines[end:]


class TutorialCatalogExtension(Extension):
    def extendMarkdown(self, md):
        md.preprocessors.register(TutorialCatalogPreprocessor(md), "cupcake_tutorials", 35)
