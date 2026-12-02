"""Build one app's manual with Pelican into an offline site, and optionally a .tar.gz of it.

  python -m manual --app cupcake-master --title "cupcake-master manual" --version v0.4.0 --screenshots <folder> \
    --out dist/cupcake-master

A manual without screenshots, such as the developer manual, is built without --screenshots. With --openapi, the
backend's OpenAPI schema is turned into the manual's API reference pages first; without it, a manual whose pages link to
the API reference gets a page saying the build had no schema.
"""

import argparse
import os
import subprocess
import sys
import tarfile
from pathlib import Path

from manual.openapi import links_to_reference, write_placeholder, write_reference

ROOT = Path(__file__).resolve().parent.parent


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--app", required=True)
    parser.add_argument("--title", required=True)
    parser.add_argument("--version", default="latest", help="the app release the manual describes, or latest")
    parser.add_argument("--screenshots", help="folder with the client tests' manifest.json")
    parser.add_argument("--openapi", help="the backend's OpenAPI schema, for the API reference pages")
    parser.add_argument("--out", required=True)
    parser.add_argument("--archive", help="also write the site as a .tar.gz with index.html at its top")
    args = parser.parse_args(argv)
    pages = ROOT / "content" / args.app / "pages"
    if args.openapi:
        print(f"manual: {write_reference(args.openapi, pages)} API operations")
    elif links_to_reference(pages):
        write_placeholder(pages)
        print("manual: no OpenAPI schema; the API reference says so")
    env = {**os.environ, "MANUAL_APP": args.app, "MANUAL_TITLE": args.title, "MANUAL_VERSION": args.version,
           "MANUAL_SCREENSHOTS": str(Path(args.screenshots).resolve()) if args.screenshots else ""}
    out = Path(args.out).resolve()
    result = subprocess.run(
        [sys.executable, "-m", "pelican", "--settings", "pelicanconf.py", "--output", str(out),
         "--delete-output-directory", "--fatal", "warnings"],
        cwd=ROOT, env=env,
    )
    if result.returncode != 0:
        return result.returncode
    if args.archive:
        with tarfile.open(args.archive, "w:gz") as archive:
            for item in sorted(out.iterdir()):
                archive.add(item, arcname=item.name)
    return 0


if __name__ == "__main__":
    sys.exit(main())
