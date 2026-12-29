Title: The Apple and Android apps
Order: 07a
Summary: How the native apps keep a notebook offline, queue changes for the server, and write and read portable backups.

## Layout

| Repository | Holds |
|---|---|
| `noatgnu/CupcakeiOS` | Cupcake for iOS, iPadOS and macOS (`Cupcake/`), the watch app (`CupcakeWatch`), the shared Swift package `Packages/CupcakeKit`, and the tutorial notebook's source (`TutorialSeed/`) |
| `noatgnu/CupcakeLIMSAndroid` | Cupcake for Android (`app/`), the Wear OS app (`wear/`) and the code both share (`wear-shared/`) |
| `noatgnu/cupcake-portable-format` | The backup format: its specification, JSON Schemas, example backups and conformance runner |

Both apps hold the format repository as a git submodule at `cupcake-portable-format/`, pinned to a release tag.

`Packages/CupcakeKit` is split into modules:

| Module | Covers |
|---|---|
| `CupcakeModels` | The SwiftData models of the notebook, outbox entries included |
| `CupcakeNetworking` | The API client, its request and answer types, and the `Idempotency-Key` header |
| `CupcakeSync` | Fetching from the server into the notebook, and replaying the outbox |
| `CupcakeAuth` | Sign-in and device tokens |
| `CupcakeOntology` | The offline ontology search |
| `CupcakeTranscription` | Speech to text and Bench Mode's narration parsing |
| `CupcakeWatchShared` | What the phone and the watch exchange |

The Android app is one Gradle module, by feature under `info.proteo.cupcakelims`: `protocol`, `session`, `storage`,
`metadata`, `bench`, `tutorial` and so on. `data/sync` holds the outbox; `data/backup` the backups.

## The notebook

Each app keeps a local notebook per server account: SwiftData on Apple, a Room database on Android. Screens read the
notebook, never the server. A record made on the device has a client ID, a UUID, from the start, and a server ID once
the server has it. A metadata table or column made offline has a negative ID until the server gives it a real one.

Sync never deletes a cached instrument, project, protocol, reagent or stored reagent because a list left it out: some
records are readable one at a time but not listed, such as an instrument booked in a session you can read. After a
complete list download, each cached row the list did not return gets one direct request. A 404 sets its `missingSince`,
a normal answer refreshes it, and a lost connection or other error leaves it as it is. Any fresh copy from the server
clears the mark. Lists and pickers leave missing rows out; references to them show `MissingResourceBadge`. The check is
`MissingResourceSweep.swift` in CupcakeSync and `data/sync/MissingRecordCheck.kt`. Android has no reagent table, and a
stored reagent that moved to a location the device has not cached is removed from the old location.

Changing a notebook model's stored shape needs a new schema version: on Apple a `CupcakeNotebookSchemaV` entry with
frozen copies of the previous shape in `CupcakeNotebookFrozenModels.swift` and a migration stage, checked by
`NotebookSchemaVersionTests`; on Android a Room version bump, a migration in `NotebookMigrations.kt` and the exported
schema JSON. `missingSince` is Apple schema 9.0.0 and Android version 32. Android version 33 adds
`instrumentUsageServerId` to step annotations, so a session's booking can show its instrument as missing. Opening a
session fills in that link for booking notes made on the web or another device: each unlinked note gets one
`instrument-usage-step-annotations/?step_annotation=<id>` request, then its usage (and the instrument, if it is not
cached) is fetched and cached. The server deletes the usage and link along with the instrument, so the link has to be
cached while the instrument still exists.

Android version 34 adds the job's `instrumentServerId` and a `job_bookings` table, the booking-type job annotations
that the job notes list leaves out. Jobs work the same way as sessions: opening a job requests
`instrument-usage-job-annotations/?instrument_job_annotation=<id>` for each unlinked booking, and on Apple the
booking annotations in `CachedInstrumentJobAnnotation` get the same refresh. Booking from a job sets the job's
instrument, creates the usage and a `booking` job annotation, links the two, and caches the usage. Notebook backups
carry job bookings as `instrument_job_annotations` records and the job's instrument as `instrumentId` and
`instrumentServerId`.

## The outbox

A change made offline, or one whose direct request fails on the network, is saved to the notebook and queued in the
outbox. Sync replays the outbox in order. Each operation sends its outbox entry's ID as its `Idempotency-Key`, so the
server answers a repeated request with its first answer. From `data/sync/OutboxRepository.kt`:

```kotlin
for (entry in dao.fetchPending()) {
    try {
        IdempotencyKey.withKey(entry.id) { replay(entry) }
        dao.delete(entry.id)
    } catch (e: CancellationException) {
        throw e
    } catch (e: SyncDependencyException) {
        if (hasRejectedParent(instanceId, entry)) {
            dao.markRejected(entry.id, PARENT_REJECTED_REASON)
        } else {
            dao.recordRetry(entry.id, e.message)
        }
    } catch (e: IOException) {
        dao.recordRetry(entry.id, e.message)
    } catch (e: ApiError.Http) {
```

An entry is `pending`, `failed` or `rejected`:

| Outcome | Status |
|---|---|
| Network error, or the server still processing the same key | Kept `pending`, retried on the next sync |
| Its parent not on the server yet | Kept `pending`; `rejected` once the parent's own entry is rejected |
| 403, 404 or 410 | `rejected`: what it belongs to is no longer available |
| 400 or 422 | `rejected`, with the server's message |
| Any other error | `failed` |

`OutboxService.replayPending` in `CupcakeSync` does the same on Apple. Rejected and failed entries are listed under
**Sync Issues** in both apps.

Operations are stored by name. The names both apps use for the same change are the same; a backup carries them as
they are:

| Operation | Apple | Android |
|---|---|---|
| Protocols, sections, steps and step reagents | `createProtocol`, `createSection`, `createStep`, `createStepReagent` | the same |
| Sessions and their timers | `createSession`, `syncTimeKeeperAction` | the same |
| A text note on a step | `createTextAnnotation` | the same |
| A text note on a session, and a value in its metadata table | `createSessionTextAnnotation`, `setSessionAnnotationMetadataValue` | the same |
| Metadata values and columns | `updateMetadataColumnValue`, `bulkUpdateMetadataColumnValues`, `addMetadataColumn` | the same |
| A local SDRF file attached to a job | `attachLocalSdrfToJob` | the same |
| A job's notes | `createInstrumentJobTextNote`, `createInstrumentJobFileNote`, `updateInstrumentJobNoteTranscription`, `requestInstrumentJobNoteTranscription` | the same |
| Dictionary terms for transcription | `createTranscriptionTerm`, `updateTranscriptionTerm`, `deleteTranscriptionTerm` | the same |
| A note's transcription | `updateStepAnnotationTranscription`, `updateSessionAnnotationTranscription`, `requestStepAnnotationTranscription`, `requestSessionAnnotationTranscription` | `updateAnnotationTranscription`, `requestServerTranscription` |
| Stock and its actions | `createStoredReagent`, `updateStoredReagent`, `deleteStoredReagent`, `createReagentAction` | the same |
| Favourite metadata values | `createFavouriteMetadataOption`, `deleteFavouriteMetadataOption` | the same |
| Projects | `createProject` | the same |
| A photo, audio, video or sketch | `createStepImageAnnotation`, `createSessionAudioAnnotation` and the others by kind | `createFileAnnotation` |
| An instrument job, a booking | `createInstrumentJob`, `createInstrumentUsage` | `createJob`, `createBooking` |
| Storage access | `updateStorageObjectAccess` | `updateStorageLocationAccess` |

A new operation is added on both platforms with:

1. Its case: `OutboxOperationType` in `CupcakeModels/OutboxEntry.swift`, `OutboxOperationType` in
   `data/sync/OutboxOperationType.kt`, with the same name.
2. Its replay: a case in `OutboxService` and in `SyncCoordinator.syncAll`.
3. Its parent: the record whose rejection rejects it, in `OutboxService` and `OutboxRepository.parentClientIds`.
4. Its label in **Sync Issues**: `SyncIssuesView.swift`, `SyncIssueLabels.kt`, and the push label in `SyncProgress.swift`.
5. Its place in restoring into another account: `NotebookReconciliation` on both platforms.
6. Tests on both platforms of the offline change and its replay.

A value Bench Mode writes into a session note's metadata table is queued by column name, not column ID:
`setSessionAnnotationMetadataValue` carries `{"columnName": ..., "value": ...}`. Its replay finds the column in the
note's table on the server, or adds it.

## The metadata editor

One spreadsheet engine edits both a job's table on the server and a standalone SDRF file on the device.
`MetadataSpreadsheetEngine` and `MetadataSpreadsheetSession` (`Cupcake/Features/Jobs/MetadataSpreadsheetEngine.swift`,
`metadata/data/MetadataSpreadsheetEngine.kt`) hold selection, fill, paste, find and replace, and undo. They read and
write through a `MetadataSpreadsheetEditBackend`:

| Backend | Apple | Android |
|---|---|---|
| A job's table on the server | `ServerMetadataSpreadsheetBackend` in `MetadataTableDetailView.swift` | `makeServerBackend` in `MetadataTableEditorViewModel.kt` |
| A local SDRF file | `LocalSDRFSpreadsheetBackend` | `LocalSdrfSpreadsheetBackend` |

A new editing feature goes into the engine, so both kinds of table get it; only what differs between the server and a
file belongs in a backend.

`LocalSDRFDocumentStore` (`LocalSdrfDocumentStore` on Android) keeps each local file as its `.sdrf.tsv` and a
`.meta.json` beside it, and writes back to the file the user opened or exported, through a security-scoped bookmark on
Apple and a content URI on Android. `LocalSDRFTSVCodec` reads and writes the TSV: quoted fields, a byte order mark, CRLF
line ends and repeated column names survive a round trip.

New files start from `sdrf_bundled_templates.json`, in `Cupcake/Resources/` and `app/src/main/assets/`, so the editor
works offline. It holds the built-in SDRF schemas of a cupcake-webgui release: `build-appliance-images.yml` runs
`sync_schemas`, and `export_mobile_snapshot` publishes them with the release as the snapshot's `schema` dataset.

**Attach to Job** queues an `attachLocalSdrfToJob` entry carrying a snapshot of the file (`LocalSDRFAttachCoordinator`,
`LocalSdrfAttachCoordinator`). Its replay finds or creates the job's table, refuses a table that already has columns
unless the user chose to replace it, and imports the snapshot with `replace_existing`, `override_sample_count` and
`import_type` `user_metadata`, so staff-only columns are kept. The import's `Idempotency-Key` is the entry ID with the
snapshot's version, so edits made while the entry waits are sent as a new version.

An exported SDRF file can name the app in `comment[sdrf annotation tool]`. `SDRFAnnotationTool` (`SdrfAnnotationTool` on
Android) builds the value, `cupcake-ios`, `cupcake-macos` or `cupcake-android` with the app's version, and writes it
into a local file's export. For a server table it is sent as the export's `annotation_tool`. The
**Name Cupcake in the SDRF** choice is stored on the device and starts off; the Apple app's UI test runs reset it at
launch.

## Backups

A backup is a `.cupcakebackup` file: an encrypted envelope around a payload of NDJSON record files and attachments,
described in `spec/` of the format repository. Its pending operations are restored paused; a restored notebook never
sends them by itself.

| Part | Apple | Android |
|---|---|---|
| Writing | `Cupcake/App/NotebookBackupSnapshot.swift` | `data/backup/NotebookBackupSnapshot.kt` |
| Reading | `Cupcake/App/NotebookBackupRestore.swift` | `data/backup/NotebookBackupRestore.kt` |
| Records | `Cupcake/App/Portable*V1.swift` | `data/backup/Portable*V1.kt` |
| Restoring into another account | `Cupcake/App/NotebookReconciliation.swift` | `data/backup/NotebookReconciliation.kt` |

The format repository's `VERSION` is its contract version; `spec/compatibility-policy.md` says what each version
added. A change to a record goes there first:

1. The schema in `schemas/v1/` and the rules in `spec/records-v1.md`.
2. Example backups made by `tools/generate-fixtures.mjs`: a positive one that a reader must restore and a negative one
   it must refuse.
3. `node tools/freeze-fixtures.mjs --version <version>`, which records their hashes in `fixtures/frozen.json`. Frozen
   backups never change; every app release keeps reading the backups of every earlier version.
4. The readers and writers of both apps.

Each app's fixture test reads `fixtures/v1/manifest.json` from its submodule and restores every positive backup and
refuses every negative one: `PortableFormatFixtureTests` on Apple, `PortableFormatFixtureTest` on Android. See
[Testing]({filename}testing.md) and [Releasing]({filename}releasing.md).

A backup restored into an account other than the one that made it asks the server before replaying its changes. See
the backup replay requests in [The backend]({filename}backend.md).

## The tutorial notebook

The tutorial is a bundled backup restored into a notebook of its own, with tutorials whose steps complete when a
record or screen in it matches. Its source is `TutorialSeed/` in the Apple repository; `TutorialSeed/README.md` covers
its records, how to add a tutorial, and its build:

```bash
node TutorialSeed/build-seed.mjs
node TutorialSeed/validate-content.mjs
```

The build writes the backup and the tutorials into both apps. Screens, controls and completion fields a tutorial uses
are listed in `TutorialSeed/contract/`, which both apps' tests check their own screens and fields against.
