Title: Getting started
Order: 01
Summary: Signing in on the Mac app and finding your way around Settings.

Cupcake for Mac keeps the sample metadata of proteomics experiments in tables that follow the SDRF format, protocols
and sessions for your lab notebook, and inventory for your lab's storage and instruments.

## Settings

Settings opens from the **Cupcake** menu's **Settings…** (⌘,), as its own window.

![](shot:gui-macos/settings-appearance)

**Appearance** switches between light, dark or following the system, and sets a fixed text size for session steps.

![](shot:gui-macos/settings-account)

**Account** shows your profile. **API Tokens** issues long-lived tokens other devices or scripts can use to call the
API directly without signing in.

![](shot:gui-macos/settings-api-tokens)

**Connection** includes **Work Offline**, which queues your changes instead of sending them until you turn it back
off.

![](shot:gui-macos/settings-connection)

## protocols.io

Connect a protocols.io account to browse, import and export protocols with it.

![](shot:gui-macos/settings-protocols-io)

## Metadata and vocabularies

**Metadata** sets the default SDRF schema new tables start from.

![](shot:gui-macos/settings-metadata)

**Offline Ontology Data** downloads reference ontologies so metadata columns can look up terms without a network
connection.

![](shot:gui-macos/settings-offline-ontology-data)

**Ontology Browser** searches those terms directly, offline or online.

![](shot:gui-macos/settings-ontology-browser)

**Vocabularies** lists every vocabulary a metadata column can use, including ones an administrator added, with how
many terms each has.

![](shot:gui-macos/settings-vocabularies)

## Transcription

**Transcription** sets how audio and video annotations are transcribed, which WhisperKit models are downloaded, and
your personal **My Dictation Terms**. See [Dictation and Translation]({filename}dictation.md) for choosing an engine,
recording in other languages, translating to English and adding dictation terms.

![](shot:gui-macos/settings-transcription)

## Downloads on this device

Whisper models, the Bench Mode wake-word model and offline ontology data download in a queue on your Mac. Start a
download from **Settings** and carry on working: you can close Settings, and the download keeps going in the
background. At most two downloads run at once; the rest wait their turn.

![](shot:steps-macos/downloads-01-settings)

To see what is downloading, choose **Window > Async Tasks**. Downloads appear under **On this device**, above the tasks
running on the server. Each download can be paused, resumed or cancelled. A paused download picks up where it stopped.
If a download fails because the connection dropped, Cupcake tries again on its own, up to three times; after that it is
marked **Failed** and you can retry it.

![](shot:steps-macos/downloads-02-task-center)

Downloads larger than 100 MB, such as the larger WhisperKit models, wait for an unmetered connection by default. Turn
off **Only on Wi-Fi** on a download to let it use any connection.

If you record a dictation note while the model it needs is still downloading, the note waits and is transcribed on your
Mac once the download finishes, rather than being sent to the server.

## Backup & Restore

**Backup & Restore** exports encrypted `.cupcakebackup` archives off your Mac, restores backups offline, reconciles
restored notebooks with a server, and recovers saved upgrade recovery ZIPs. See
[Backup, restore and recovery]({filename}backup-and-recovery.md) for full walkthroughs.

## Guided tutorials

Use the [guided tutorials]({filename}tutorials.md) to practise in an offline notebook with sample data.

## Open source licenses

In the **Settings** window, choose **Help > Open Source Licenses** to see the open source software Cupcake is built with. Select a library to read its version, authors, and full license text. The list is generated from the app's dependencies each time the app is built, so it always matches the version you have installed.
