Title: Screenshots for the manuals
Order: 09
Summary: How the step tests take the manuals' screenshots, and how they reach a manual.

## Taking them

A step test saves a screenshot at each step with `tab.step(name, caption)`. With `CUPCAKE_SCREENSHOTS_DIR` set,
each one is written to `<folder>/<lineup>/<name>.png` and listed with its caption in `<folder>/manifest.json`. From
`test_gui_steps_plugins.py`:

```python
preview.locator("button.install").click()
row = tab.page.locator(f"tr[data-plugin='{PLUGIN}']")
expect(row.locator(".service")).to_contain_text("Running", timeout=180000)
expect(row.locator(".status")).to_contain_text("running", timeout=60000)
tab.step("plugin-03-installed", "The plugin installed, registered with the backend and running")
```

Before each screenshot, tailnet names and Tailscale addresses on the page are replaced by `your-tailnet.ts.net`,
`100.x.y.z` and `fd7a:115c:a1e0::`, and put back after it. The manifest's host is masked the same way.

## Step test patterns

- `modal(tab)` returns the open dialog once the requests it made on opening have finished.
- A search field is filled once it has the class `ng-pristine`.
- A step's screenshot is taken once the page shows the step's result, such as `running`.
- `tab.step(name, caption, busy_ok=True)` allows a loading indicator that belongs to the step, such as a button
  waiting on a dialog.
- Buttons are found by their label on the page, such as **New Lab Group**.

## Putting them in a manual

`tools/sync_shots.py` copies a run's screenshots into one manual, replacing those with the same file:

```bash
poetry run python tools/sync_shots.py /tmp/docs-run/cupcake-shots cupcake-vanilla '^(gui|steps)-vanilla/' \
    --manual-repo ../../../cupcake-manual
```

```text
90 screenshots copied into .../cupcake-manual/screenshots/cupcake-vanilla
```

A page shows one with `![](shot:<lineup>/<name>)`, such as `steps-vanilla/excel-03-dropdown`; inside a numbered step, indent it by four spaces.
Then build the manual, which stops on a screenshot that is not there or a broken link:

```bash
poetry run python -m manual --app cupcake-vanilla --title "Cupcake Vanilla manual" \
    --screenshots screenshots/cupcake-vanilla --out site/cupcake-vanilla
```

`tools/contact.py` makes a contact sheet of a run's screenshots to look over before syncing them.
