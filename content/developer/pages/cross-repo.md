Title: Changes across repositories
Order: 10
Summary: Making a change that touches the backend, a library and an app, and what CI checks in each repository.

## Order of work

A feature that needs a new API call goes through the repositories in order:

1. Backend: the endpoint, its serializer and schema, and its tests.
2. Library: the service method and model in `cupcake-vanilla-ng/projects/<library>`, a version bump, and a build.
3. App: the screen, its spec, and a build against the library.
4. Client tests: a step test for the user action, with its screenshots.
5. Manual: the steps and screenshots on the user manual's page.

From the change that lets a draft job's table lose chosen samples:

| Repository | Change |
|---|---|
| cupcake_vanilla | `MetadataTable.remove_samples`, `POST /api/v1/metadata-tables/{id}/remove_samples/`, `test_remove_samples.py` |
| cupcake-vanilla-ng | `MetadataTableService.removeSamples` and `SamplesRemovedResponse`, cupcake-vanilla 1.4.23 |
| cupcake-webgui | `SampleRemovalModal` and the job wizard's resize, with their specs |
| client tests | `test_drafting_a_job_and_changing_its_samples` |
| cupcake-manual | "Changing the number of samples in a draft" on the jobs page |

A change to the native apps goes through the backend, the backup format when it adds to a backup, and both apps.
From Bench Mode writing values into a session note's metadata table:

| Repository | Change |
|---|---|
| cupcake_vanilla | None: the apps use `add_metadata_column`, `update_column_value` and `metadata_table` on `/api/v1/session-annotations/{id}/` |
| cupcake-portable-format | `sessionAnnotationId` on a metadata table, contract 1.2.0, with a positive and a negative example backup |
| CupcakeiOS | The `setSessionAnnotationMetadataValue` operation, the link between a note and its table, Bench Mode's **Values go to** picker, and their tests |
| CupcakeLIMSAndroid | The same operation, the session note API, the picker, and their tests |
| CupcakeiOS, CupcakeLIMSAndroid | The submodule moved to `v1.2.0` |

## An app against an unpublished library

The Vanilla app builds against `dist` in its own repository. For Cupcake, the built library is copied over the
published one for the run:

```bash
cp -r node_modules/@noatgnu/cupcake-vanilla /tmp/published-cupcake-vanilla
rm -rf node_modules/@noatgnu/cupcake-vanilla
cp -r ../cupcake-vanilla-ng/dist/cupcake-vanilla node_modules/@noatgnu/cupcake-vanilla
npx ng build && npx ng test --watch=false --browsers=ChromeHeadlessNoSandbox
rm -rf node_modules/@noatgnu/cupcake-vanilla
cp -r /tmp/published-cupcake-vanilla node_modules/@noatgnu/cupcake-vanilla
```

The app is moved to the new version with `npm install` once it is on npm; see [Releasing]({filename}releasing.md).

## CI

| Repository | Workflow | Runs |
|---|---|---|
| cupcake_vanilla | `ci.yml` | The backend tests, the desktop integration, the plugin integration and lint, on every push to master |
| cupcake_vanilla | `publish-images.yml`, `build-portable.yml` | The images and the portable build, for each release |
| cupcake-vanilla-ng | `unit-tests.yml` | Every library built and its unit tests, then the Vanilla app's unit tests and build |
| cupcake-vanilla-ng | `ci.yml` | The desktop app: its Go tests, its UI tests and its builds |
| cupcake-vanilla-ng | `e2e.yml`, `excel-addin-test.yml` | The Vanilla app built for the appliance and its end-to-end tests, and the Excel add-in's tests |
| cupcake-webgui | `unit-tests.yml` | The Cupcake app's unit tests and build |
| cupcake-webgui | `ci.yml`, `e2e.yml` | The desktop app's tests and builds, and the Cupcake app's end-to-end tests |
| cupcake-webgui | `build-appliance-images.yml` | The appliance and k3s node images, started by hand |
| cupcake-portable-format | `conformance.yml` | Every example backup against the format's reader |
| cupcake-manual | `manual.yml` | The manuals' tests, the build of every manual, and their publication; also daily, for the newest backend release's API schema |

The unit tests run on every push and pull request; the same commands run them locally, see
[Testing]({filename}testing.md).

A job that failed on a download is run again with `gh run rerun <run id> --failed`.
