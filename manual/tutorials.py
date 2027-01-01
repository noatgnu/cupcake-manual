import copy
import json
import re
import shutil
from dataclasses import dataclass, field
from pathlib import Path

APP_TARGETS = {
    "cupcake-ios": ("ios", ()),
    "cupcake-macos": ("macos", ()),
    "cupcake-android": ("android-play", ("android-foss",)),
    "cupcake-windows": ("windows", ()),
}

TARGET_LABELS = {
    "ios": "iPhone and iPad",
    "macos": "Mac",
    "android-play": "Google Play build",
    "android-foss": "FOSS build",
    "windows": "Windows",
}

TOKEN_PATTERN = re.compile(r"\{\{([a-z][a-zA-Z0-9._-]*)\}\}")
OVERRIDE_FIELDS = ("title", "body", "anchor", "fallbackAnchor", "completion")


@dataclass
class RenderedStep:
    id: str
    title: str
    body: str
    variant_notes: list[tuple[str, str, str]] = field(default_factory=list)


@dataclass
class RenderedTutorial:
    id: str
    title: str
    summary: str
    topic: str
    estimated_minutes: int
    steps: list[RenderedStep]
    omitted_in_targets: list[str] = field(default_factory=list)


def default_targets_for_app(app_name):
    return APP_TARGETS.get(app_name)


def simplify_condition(condition, target_id, target_def, capabilities):
    if isinstance(condition, str):
        if condition.startswith("target:"):
            return condition[len("target:"):] == target_id
        if condition.startswith("platform:"):
            return condition[len("platform:"):] == target_def["platform"]
        cap_def = capabilities[condition]
        if cap_def["kind"] == "static":
            return bool(target_def["capabilities"][condition])
        return condition
    if "not" in condition:
        inner = simplify_condition(condition["not"], target_id, target_def, capabilities)
        if isinstance(inner, bool):
            return not inner
        if isinstance(inner, dict) and "not" in inner:
            return inner["not"]
        return {"not": inner}
    if "all" in condition:
        remaining = []
        for child in condition["all"]:
            value = simplify_condition(child, target_id, target_def, capabilities)
            if value is False:
                return False
            if value is not True:
                remaining.append(value)
        if not remaining:
            return True
        if len(remaining) == 1:
            return remaining[0]
        return {"all": remaining}
    if "any" in condition:
        remaining = []
        for child in condition["any"]:
            value = simplify_condition(child, target_id, target_def, capabilities)
            if value is True:
                return True
            if value is not False:
                remaining.append(value)
        if not remaining:
            return False
        if len(remaining) == 1:
            return remaining[0]
        return {"any": remaining}
    raise ValueError(f"Unsupported condition: {condition!r}")


def evaluate_condition(condition, target_id, target_def, capabilities, runtime_capabilities):
    if isinstance(condition, str):
        if condition.startswith("target:"):
            return condition[len("target:"):] == target_id
        if condition.startswith("platform:"):
            return condition[len("platform:"):] == target_def["platform"]
        cap_def = capabilities[condition]
        if cap_def["kind"] == "static":
            return bool(target_def["capabilities"][condition])
        return bool((runtime_capabilities or {}).get(condition, False))
    if "not" in condition:
        return not evaluate_condition(
            condition["not"], target_id, target_def, capabilities, runtime_capabilities
        )
    if "all" in condition:
        return all(
            evaluate_condition(child, target_id, target_def, capabilities, runtime_capabilities)
            for child in condition["all"]
        )
    if "any" in condition:
        return any(
            evaluate_condition(child, target_id, target_def, capabilities, runtime_capabilities)
            for child in condition["any"]
        )
    raise ValueError(f"Unsupported condition: {condition!r}")


def resolve_for_target(tutorial, target_id, target_def, capabilities):
    simplified_requires = None
    if "requires" in tutorial:
        result = simplify_condition(tutorial["requires"], target_id, target_def, capabilities)
        if result is False:
            return None
        if result is not True:
            simplified_requires = result

    platform = target_def["platform"]
    resolved_steps = []
    for step in tutorial["steps"]:
        simplified_when = None
        if "when" in step:
            result = simplify_condition(step["when"], target_id, target_def, capabilities)
            if result is False:
                continue
            if result is not True:
                simplified_when = result

        base = {
            "id": step["id"],
            "title": step["title"],
            "body": (step.get("bodyOverrides") or {}).get(platform, step["body"]),
            "completion": copy.deepcopy(step["completion"]),
        }
        anchor = (step.get("anchorOverrides") or {}).get(platform, step.get("anchor"))
        if anchor is not None:
            base["anchor"] = anchor
        if step.get("fallbackAnchor") is not None:
            base["fallbackAnchor"] = step["fallbackAnchor"]

        kept_variants = []
        for variant in step.get("variants") or []:
            simplified = simplify_condition(variant["when"], target_id, target_def, capabilities)
            if simplified is False:
                continue
            if simplified is True:
                for field_name in OVERRIDE_FIELDS:
                    if field_name not in variant:
                        continue
                    for earlier in kept_variants:
                        if field_name not in earlier:
                            if field_name in ("anchor", "fallbackAnchor"):
                                earlier[field_name] = base.get(field_name)
                            else:
                                earlier[field_name] = copy.deepcopy(base[field_name])
                    if field_name in ("anchor", "fallbackAnchor"):
                        if variant[field_name] is None:
                            base.pop(field_name, None)
                        else:
                            base[field_name] = variant[field_name]
                    else:
                        base[field_name] = copy.deepcopy(variant[field_name])
                break
            next_variant = {"when": simplified}
            if "id" in variant:
                next_variant["id"] = variant["id"]
            for field_name in OVERRIDE_FIELDS:
                if field_name in variant:
                    next_variant[field_name] = copy.deepcopy(variant[field_name])
            kept_variants.append(next_variant)

        built_step = {
            "id": base["id"],
            "title": base["title"],
            "body": base["body"],
        }
        if "anchor" in base:
            built_step["anchor"] = base["anchor"]
        if "fallbackAnchor" in base:
            built_step["fallbackAnchor"] = base["fallbackAnchor"]
        if simplified_when is not None:
            built_step["when"] = simplified_when
        if kept_variants:
            built_step["variants"] = kept_variants
        built_step["completion"] = base["completion"]
        resolved_steps.append(built_step)

    if not resolved_steps:
        return None
    built = {
        "id": tutorial["id"],
        "version": tutorial["version"],
        "language": tutorial.get("language", "en"),
        "title": tutorial["title"],
        "summary": tutorial["summary"],
        "topic": tutorial.get("topic") or "Other",
        "estimatedMinutes": tutorial["estimatedMinutes"],
    }
    if simplified_requires is not None:
        built["requires"] = simplified_requires
    built["steps"] = resolved_steps
    return built


def resolve_at_runtime(tutorial, target_id, target_def, capabilities, runtime_capabilities):
    snapshot = dict(runtime_capabilities or {})
    if "requires" in tutorial:
        if not evaluate_condition(tutorial["requires"], target_id, target_def, capabilities, snapshot):
            return None
    platform = target_def["platform"]
    resolved_steps = []
    for step in tutorial["steps"]:
        if "when" in step:
            if not evaluate_condition(step["when"], target_id, target_def, capabilities, snapshot):
                continue
        resolved = {
            "id": step["id"],
            "title": step["title"],
            "body": (step.get("bodyOverrides") or {}).get(platform, step["body"]),
            "anchor": (step.get("anchorOverrides") or {}).get(platform, step.get("anchor")),
            "fallbackAnchor": step.get("fallbackAnchor"),
            "completion": copy.deepcopy(step["completion"]),
        }
        for variant in step.get("variants") or []:
            if evaluate_condition(variant["when"], target_id, target_def, capabilities, snapshot):
                if "title" in variant:
                    resolved["title"] = variant["title"]
                if "body" in variant:
                    resolved["body"] = variant["body"]
                if "anchor" in variant:
                    resolved["anchor"] = variant["anchor"]
                if "fallbackAnchor" in variant:
                    resolved["fallbackAnchor"] = variant["fallbackAnchor"]
                if "completion" in variant:
                    resolved["completion"] = copy.deepcopy(variant["completion"])
                break
        resolved_steps.append(resolved)
    if not resolved_steps:
        return None
    return {
        "id": tutorial["id"],
        "version": tutorial["version"],
        "language": tutorial.get("language", "en"),
        "title": tutorial["title"],
        "summary": tutorial["summary"],
        "topic": tutorial.get("topic") or "Other",
        "estimatedMinutes": tutorial["estimatedMinutes"],
        "steps": resolved_steps,
    }


def _render_tokens(text, fallbacks):
    def replace(match):
        name = match.group(1)
        if name not in fallbacks:
            raise ValueError(f"Missing fallback for tutorial token {{{{{name}}}}}")
        return fallbacks[name]

    return TOKEN_PATTERN.sub(replace, text)


def _is_source_repo(root):
    return (
        (root / "content" / "tutorials" / "order.json").is_file()
        and (root / "contract" / "targets.json").is_file()
    )


def _locate_built_target_dir(source, target):
    root = Path(source)
    candidates = [root / target / "tutorials"]
    if (root / "tutorials" / "index.json").is_file():
        index_data = json.loads((root / "tutorials" / "index.json").read_text(encoding="utf-8"))
        if index_data.get("target") in (None, target):
            candidates.append(root / "tutorials")
    if (root / "index.json").is_file():
        index_data = json.loads((root / "index.json").read_text(encoding="utf-8"))
        if index_data.get("target") in (None, target):
            candidates.append(root)
    for candidate in candidates:
        if (candidate / "index.json").is_file():
            return candidate
    return None


def _load_single_target(source, target):
    root = Path(source)
    if _is_source_repo(root):
        content_dir = root / "content" / "tutorials"
        contract_dir = root / "contract"
        targets_contract = json.loads((contract_dir / "targets.json").read_text(encoding="utf-8"))
        capabilities_contract = json.loads((contract_dir / "capabilities.json").read_text(encoding="utf-8"))
        if target not in targets_contract["targets"]:
            raise ValueError(f"Unknown tutorial target: {target}")
        target_def = targets_contract["targets"][target]
        capabilities = capabilities_contract["capabilities"]
        fallbacks = {
            name: spec["fallback"][target]
            for name, spec in (capabilities_contract.get("tokens") or {}).items()
            if target in spec.get("fallback", {})
        }
        order = json.loads((content_dir / "order.json").read_text(encoding="utf-8"))
        tutorials = []
        for tutorial_id in order:
            raw = json.loads((content_dir / f"{tutorial_id}.json").read_text(encoding="utf-8"))
            resolved = resolve_for_target(raw, target, target_def, capabilities)
            if resolved is None:
                continue
            tutorials.append(
                RenderedTutorial(
                    id=resolved["id"],
                    title=_render_tokens(resolved["title"], fallbacks),
                    summary=_render_tokens(resolved["summary"], fallbacks),
                    topic=resolved["topic"],
                    estimated_minutes=resolved["estimatedMinutes"],
                    steps=[
                        RenderedStep(
                            id=step["id"],
                            title=_render_tokens(step["title"], fallbacks),
                            body=_render_tokens(step["body"], fallbacks),
                        )
                        for step in resolved["steps"]
                    ],
                )
            )
        return tutorials

    built_dir = _locate_built_target_dir(source, target)
    if built_dir is None:
        raise FileNotFoundError(f"No built tutorials for target {target} or source repo found at {source}")
    index = json.loads((built_dir / "index.json").read_text(encoding="utf-8"))
    fallbacks = dict(index.get("tokenFallbacks") or {})
    tutorials = []
    for tutorial_id in index["tutorials"]:
        raw = json.loads((built_dir / f"{tutorial_id}.json").read_text(encoding="utf-8"))
        tutorials.append(
            RenderedTutorial(
                id=raw["id"],
                title=_render_tokens(raw["title"], fallbacks),
                summary=_render_tokens(raw["summary"], fallbacks),
                topic=raw.get("topic") or "Other",
                estimated_minutes=raw["estimatedMinutes"],
                steps=[
                    RenderedStep(
                        id=step["id"],
                        title=_render_tokens(step["title"], fallbacks),
                        body=_render_tokens(step["body"], fallbacks),
                    )
                    for step in raw["steps"]
                ],
            )
        )
    return tutorials


def load_tutorials(source, target, extra_targets=()):
    primary = _load_single_target(source, target)
    extra_maps = {
        extra: {item.id: item for item in _load_single_target(source, extra)}
        for extra in extra_targets
        if extra != target
    }
    for tutorial in primary:
        for extra, by_id in extra_maps.items():
            other = by_id.get(tutorial.id)
            if other is None:
                tutorial.omitted_in_targets.append(extra)
                continue
            other_steps = {step.id: step for step in other.steps}
            for step in tutorial.steps:
                other_step = other_steps.get(step.id)
                if other_step is None:
                    step.variant_notes.append((extra, "", "This step is not included in this build."))
                elif other_step.title != step.title or other_step.body != step.body:
                    step.variant_notes.append((extra, other_step.title, other_step.body))
    return primary


def clean_tutorials(pages):
    shutil.rmtree(Path(pages) / "tutorial", ignore_errors=True)


def _page_order(pages):
    tutorials_page = Path(pages) / "tutorials.md"
    if tutorials_page.is_file():
        for line in tutorials_page.read_text(encoding="utf-8").splitlines():
            if line.lower().startswith("order:"):
                return line.split(":", 1)[1].strip()
    return "11"


def render_catalog_markdown(tutorials):
    groups = {}
    for tutorial in tutorials:
        groups.setdefault(tutorial.topic, []).append(tutorial)
    lines = ["## Topics covered", ""]
    for topic, items in groups.items():
        lines += [f"### {topic}", ""]
        for item in items:
            note = ""
            if item.omitted_in_targets:
                labels = ", ".join(TARGET_LABELS.get(t, t) for t in item.omitted_in_targets)
                note = f" *(Not included in the {labels}.)*"
            lines.append(
                f"- **[{item.title}]({{filename}}tutorial/{item.id}.md)** ({item.estimated_minutes} min): "
                f"{item.summary}{note}"
            )
        lines.append("")
    return "\n".join(lines).rstrip()


def write_tutorials(source, pages, target, extra_targets=()):
    tutorials = load_tutorials(source, target, extra_targets=extra_targets)
    pages_dir = Path(pages)
    folder = pages_dir / "tutorial"
    shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir(parents=True)
    order = _page_order(pages_dir)

    for item in tutorials:
        lines = [
            f"Title: {item.title}",
            f"Slug: tutorial-{item.id}",
            f"Order: {order}",
            "Status: hidden",
            f"Summary: {item.summary}",
            "",
            "[Tutorials]({filename}../tutorials.md)",
            "",
            f"{item.summary} Estimated time: {item.estimated_minutes} min.",
            "",
        ]
        if item.omitted_in_targets:
            labels = ", ".join(TARGET_LABELS.get(t, t) for t in item.omitted_in_targets)
            lines += [f"*Not included in the {labels}.*", ""]
        lines += ["## Steps", ""]
        for idx, step in enumerate(item.steps, 1):
            lines.append(f"{idx}. **{step.title}**")
            lines.append("")
            lines.append(f"    {step.body}")
            for extra_target, alt_title, alt_body in step.variant_notes:
                label = TARGET_LABELS.get(extra_target, extra_target)
                title_note = f" ({alt_title})" if alt_title and alt_title != step.title else ""
                lines.append("")
                lines.append(f"    *In the {label}{title_note}:* {alt_body}")
            lines.append("")
        (folder / f"{item.id}.md").write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")

    catalog_md = render_catalog_markdown(tutorials)
    return tutorials, catalog_md
