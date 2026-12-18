import re

ICONS = {
    "web": (
        "Web",
        '<svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true" focusable="false"><circle cx="8" cy="8" '
        'r="6.25" fill="none" stroke="currentColor" stroke-width="1.3"/><path d="M1.75 8h12.5M8 1.75c1.9 2 2.6 4 2.6 '
        '6.25S9.9 12.25 8 14.25M8 1.75C6.1 3.75 5.4 5.75 5.4 8s.7 4.25 2.6 6.25" fill="none" stroke="currentColor" '
        'stroke-width="1.3"/></svg>',
    ),
    "desktop": (
        "Desktop app",
        '<svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true" focusable="false"><rect x="1.75" y="2.5" '
        'width="12.5" height="8.5" rx="1.2" fill="none" stroke="currentColor" stroke-width="1.3"/><path d="M5.5 '
        '13.75h5M8 11v2.75" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/></svg>',
    ),
}

HEADING = re.compile(r"<h2([^>]*)>(.*?)</h2>", re.S)
APPS_ATTRIBUTE = re.compile(r'\s+apps="([^"]*)"')


class PlatformProblem(Exception):
    pass


def parse(value, known, where):
    apps = [item.strip() for item in value.split(",") if item.strip()]
    unknown = [app for app in apps if app not in known]
    if unknown or not apps:
        raise PlatformProblem(f"{where}: apps must be some of {', '.join(known)}, not {value!r}")
    return [app for app in known if app in apps]


def badge(apps):
    names = [ICONS[app][0] for app in apps]
    label = "Available in: " + ", ".join(names)
    icons = "".join(f'<span class="app-icon app-{app}" title="{ICONS[app][0]}">{ICONS[app][1]}</span>' for app in apps)
    return f'<span class="apps" role="img" aria-label="{label}">{icons}</span>'


def legend(known):
    items = "".join(
        f'<span class="apps-legend-item"><span class="app-icon app-{app}" aria-hidden="true">{ICONS[app][1]}</span>'
        f"{ICONS[app][0]}</span>"
        for app in known
    )
    return f'<p class="apps-legend">Each section is marked with where it applies: {items}</p>'


def mark_sections(content, page_apps, known, where):
    def replace(match):
        attributes, inner = match.group(1), match.group(2)
        found = APPS_ATTRIBUTE.search(attributes)
        apps = page_apps
        if found:
            apps = parse(found.group(1), known, f"{where}, section {inner.strip()!r}")
            if not set(apps) <= set(page_apps):
                raise PlatformProblem(f"{where}: section {inner.strip()!r} lists apps the page does not")
            attributes = APPS_ATTRIBUTE.sub("", attributes)
        return f"<h2{attributes}>{inner} {badge(apps)}</h2>"

    return HEADING.sub(replace, content)
