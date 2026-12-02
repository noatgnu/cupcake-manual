"""Turn the backend's OpenAPI schema into Markdown pages of the developer manual: an index and one page per tag."""

import re
import shutil
from pathlib import Path

import yaml

METHODS = ("get", "post", "put", "patch", "delete")
ORDER = "22"


def _cell(text):
    """Text that fits in one cell of a Markdown table."""
    return re.sub(r"\s+", " ", str(text or "")).replace("|", "\\|").strip()


def _name(ref):
    return ref.rsplit("/", 1)[-1]


def _type(schema):
    """A short description of a schema's type, such as integer, string (date-time), MetadataTable or array of Tag."""
    if not schema:
        return ""
    if "$ref" in schema:
        return _name(schema["$ref"])
    for combiner in ("oneOf", "anyOf", "allOf"):
        if combiner in schema:
            return " or ".join(filter(None, (_type(part) for part in schema[combiner])))
    kind = schema.get("type", "object")
    if kind == "array":
        return f"array of {_type(schema.get('items'))}"
    if schema.get("enum"):
        return "one of " + ", ".join(f"`{value}`" for value in schema["enum"] if value not in (None, ""))
    if schema.get("format"):
        return f"{kind} ({schema['format']})"
    return kind


def _resolve(schema, components):
    while schema and "$ref" in schema:
        schema = components.get(_name(schema["$ref"]), {})
    return schema or {}


def _fields(schema, components):
    """Rows of a table of an object schema's fields: name, type, whether required, and description."""
    schema = _resolve(schema, components)
    required = set(schema.get("required", []))
    rows = []
    for field, spec in (schema.get("properties") or {}).items():
        kind = _type(spec)
        if spec.get("nullable"):
            kind += ", or null"
        notes = "read only" if spec.get("readOnly") else ""
        rows.append(f"| `{field}` | {_cell(kind)} | {'yes' if field in required else ''} | "
                    f"{_cell(spec.get('description') or spec.get('title') or notes)} |")
    return rows


def _body(content, components):
    """The Markdown of a request or response body: its media type, its schema and the schema's fields."""
    lines = []
    for media, spec in (content or {}).items():
        schema = spec.get("schema", {})
        lines.append(f"`{media}`: {_type(schema)}")
        rows = _fields(schema.get("items", schema) if schema.get("type") == "array" else schema, components)
        if rows:
            lines += ["", "| Field | Type | Required | Description |", "|---|---|---|---|", *rows]
        break
    return lines


def _operation(method, path, operation, components):
    lines = [f"## {method.upper()} {path}", ""]
    text = operation.get("description") or operation.get("summary")
    if text:
        lines += [text.strip(), ""]
    parameters = operation.get("parameters") or []
    if parameters:
        lines += ["| Parameter | In | Type | Required | Description |", "|---|---|---|---|---|"]
        for parameter in parameters:
            lines.append(f"| `{parameter['name']}` | {parameter['in']} | {_cell(_type(parameter.get('schema')))} | "
                         f"{'yes' if parameter.get('required') else ''} | {_cell(parameter.get('description'))} |")
        lines.append("")
    body = (operation.get("requestBody") or {}).get("content")
    if body:
        lines += ["**Request**", "", *_body(body, components), ""]
    responses = operation.get("responses") or {}
    if responses:
        lines += ["| Response | Description | Body |", "|---|---|---|"]
        for code, response in responses.items():
            content = response.get("content") or {}
            schema = next(iter(content.values()), {}).get("schema", {}) if content else {}
            lines.append(f"| {code} | {_cell(response.get('description'))} | {_cell(_type(schema))} |")
        lines.append("")
        success = next((responses[code] for code in ("200", "201") if code in responses), None)
        if success and success.get("content"):
            lines += ["**Answer**", "", *_body(success["content"], components), ""]
    return lines


def links_to_reference(pages):
    """Whether a page in the folder pages links to the API reference."""
    return any("api-reference.md" in page.read_text() for page in Path(pages).glob("*.md")
               if page.name != "api-reference.md")


def write_placeholder(pages):
    """Write an API reference page for a build without a schema, removing any reference written before."""
    shutil.rmtree(Path(pages) / "api", ignore_errors=True)
    (Path(pages) / "api-reference.md").write_text("\n".join([
        "Title: API reference",
        f"Order: {ORDER}",
        "Summary: Every endpoint of the backend's API, from its OpenAPI schema.",
        "",
        "This build of the manual had no OpenAPI schema. The backend serves it at `/api/schema/` to signed-in users, and "
        "each backend release attaches it as `openapi.yaml`.",
    ]) + "\n")


def write_reference(schema_file, pages):
    """
    Write the API reference for the schema in schema_file into the folder pages/api, replacing what is there: an index
    page and one hidden page per tag. Returns the number of operations written.
    """
    schema = yaml.safe_load(Path(schema_file).read_text())
    components = schema.get("components", {}).get("schemas", {})
    folder = Path(pages) / "api"
    shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir(parents=True)
    tags = {}
    for path, methods in schema.get("paths", {}).items():
        for method, operation in methods.items():
            if method in METHODS:
                tag = (operation.get("tags") or ["other"])[0]
                tags.setdefault(tag, []).append((method, path, operation))
    for tag, operations in tags.items():
        lines = [f"Title: API: {tag}", f"Slug: api-{tag}", f"Order: {ORDER}", "Status: hidden",
                 f"Summary: The {len(operations)} operations tagged {tag}.", "",
                 "[API reference]({filename}../api-reference.md)", ""]
        for method, path, operation in sorted(operations, key=lambda item: (item[1], METHODS.index(item[0]))):
            lines += _operation(method, path, operation, components)
        (folder / f"{tag}.md").write_text("\n".join(lines) + "\n")
    info = schema.get("info", {})
    schemes = schema.get("components", {}).get("securitySchemes", {})
    index = [
        "Title: API reference",
        f"Order: {ORDER}",
        "Summary: Every endpoint of the backend's API, from its OpenAPI schema.",
        "",
        f"{_cell(info.get('description'))} Generated from the OpenAPI schema of the release, version "
        f"{info.get('version', '')}; the backend serves the same schema at `/api/schema/` to signed-in users.",
        "",
        "| Sign-in | Kind | Sent as |",
        "|---|---|---|",
        *(f"| `{name}` | {_cell(spec.get('type'))} {_cell(spec.get('scheme', ''))} | "
          f"{_cell(spec.get('name') or spec.get('bearerFormat') or spec.get('in', ''))} |" for name, spec in schemes.items()),
        "",
        "| Tag | Operations |",
        "|---|---|",
        *(f"| [{tag}]({{filename}}api/{tag}.md) | {len(tags[tag])} |" for tag in sorted(tags)),
    ]
    (Path(pages) / "api-reference.md").write_text("\n".join(index) + "\n")
    return sum(len(operations) for operations in tags.values())
