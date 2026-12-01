Title: Testing
Order: 04
Summary: The unit tests of each repository, and the client tests run against a running Cupcake.

Each repository has its own unit tests. The client tests in `cupcake-webgui/provision/client-tests` run against a
running Cupcake from another machine; the step tests among them also take the manuals' screenshots. Where the client
tests run:

- [On an instance of cupcake-master]({filename}testing-instance.md)
- [On an appliance]({filename}testing-appliance.md)
- [On a local stack]({filename}testing-local.md), when neither is available
- [With a spreadsheet editor]({filename}testing-office.md), for the Excel tests
- [Screenshots for the manuals]({filename}screenshots.md)

## Backend

From `cupcake_vanilla`:

```bash
poetry run python manage.py test ccv.tests ccrv.tests ccm.tests ccsc.tests ccc.tests.test_openapi_schema \
    ccc.tests.test_response_nullability --settings=cupcake_vanilla.settings_test
poetry run pre-commit run --files <changed files>
```

```text
Ran 1402 tests in 458.760s
FAILED (errors=12, skipped=5)
```

The 12 errors are `test_vocabulary_plugin_template`, which needs its own CI job with the plugin installed.

## Angular libraries and apps

Node 22.23.2 through nvm, with Playwright's Chromium for the browser tests. From `cupcake-vanilla-ng`:

```bash
source ~/.nvm/nvm.sh && nvm use 22.23.2
export CHROME_BIN=$(ls -d ~/.cache/ms-playwright/chromium-*/chrome-linux*/chrome | tail -1)
npx ng test @noatgnu/cupcake-vanilla --watch=false --browsers=ChromeHeadlessNoSandbox
npx ng build @noatgnu/cupcake-vanilla
```

```text
TOTAL: 308 SUCCESS
```

The Vanilla app resolves the libraries from `dist` first; a changed library is built before the app. In
`cupcake-webgui`, the Cupcake app:

```bash
npx ng build
npx ng test --watch=false --browsers=ChromeHeadlessNoSandbox
```

```text
TOTAL: 573 SUCCESS
```

To test Cupcake against a library change that is not on npm yet, copy the library's `dist` folder over
`node_modules/@noatgnu/<library>` for the run, then put the published package back.

## Desktop apps

In `cupcake-wails` and `cupcake-vanilla-wails`:

```bash
go test ./backend/services/ -count=1
go vet ./backend/services/
```

## cupcake-master and the manuals

```bash
poetry run pytest -q -p no:cacheprovider --ignore=client-tests
```

```text
457 passed, 1 deselected
```

In `cupcake-manual`:

```bash
poetry run pytest -q tests
```
