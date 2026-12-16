Title: Testing
Order: 12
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

## Apple apps

From `CupcakeiOS`, the shared package, then the app's tests on macOS:

```bash
cd Packages/CupcakeKit && swift test --filter CupcakeSyncTests
```

```text
✔ Test run with 239 tests in 7 suites passed after 0.618 seconds.
```

```bash
xcodebuild test -project Cupcake.xcodeproj -scheme Cupcake -destination 'platform=macOS' \
    -only-testing:CupcakeTests/PortableFormatFixtureTests
```

```text
✔ Test readsPositiveFixture(_:) with 8 test cases passed after 1.335 seconds.
✔ Test rejectsNegativeFixture(_:) with 20 test cases passed after 1.801 seconds.
✔ Test run with 3 tests in 1 suite passed after 1.801 seconds.
```

Without `-only-testing`, every test in `CupcakeTests` runs; the on-device transcription test needs Siri and Dictation
turned on in System Settings. An iOS build is checked with `-destination 'generic/platform=iOS Simulator'`. The UI
tests in `CupcakeUITests` take over the machine; one run at a time.

## Android apps

From `CupcakeLIMSAndroid`, with `JAVA_HOME` set to Android Studio's JDK:

```bash
export JAVA_HOME="<Android Studio>/Contents/jbr/Contents/Home"
./gradlew testDebugUnitTest :app:compileDebugAndroidTestKotlin -q
```

The results are in `app/build/test-results/testDebugUnitTest/TEST-*.xml`: 353 tests, no failures. The device tests
run on the `cupcake_test` emulator:

```bash
~/Library/Android/sdk/emulator/emulator -avd cupcake_test -no-window -no-audio -no-boot-anim -no-snapshot-save &
adb -s emulator-5554 shell getprop sys.boot_completed
./gradlew :app:connectedDebugAndroidTest \
    -Pandroid.testInstrumentationRunnerArguments.class=info.proteo.cupcakelims.data.backup.PortableFormatFixtureTest
adb -s emulator-5554 emu kill
```

The results are in `app/build/outputs/androidTest-results/connected/debug/`.

## Backup format and tutorial notebook

From `cupcake-portable-format`, every example backup against the format's own reader:

```bash
node tools/conformance.mjs
```

```text
PASS [negative] notebook-dangling-session-annotation-table -> danglingReference

Conformance suite passed: 28/28 checks.
```

Both apps run the same example backups from their submodule in their fixture tests above. To try an unreleased
format change in an app, copy the format repository over the submodule for the run, then put the submodule back with
`git checkout -- . && git clean -fd` inside it.

From `CupcakeiOS`, the tutorials against the tutorial contract:

```bash
node TutorialSeed/validate-content.mjs
node --test TutorialSeed/validate-content.test.mjs
```

```text
# tests 13
# pass 13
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
