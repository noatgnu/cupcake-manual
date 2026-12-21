Title: Getting started
Order: 01
Summary: Signing in on Android and finding your way around the More tab.

Cupcake for Android keeps the sample metadata of proteomics experiments in tables that follow the SDRF format,
protocols and sessions for your lab notebook, and inventory for your lab's storage and instruments.

## The More tab

The bottom navigation bar has five tabs: Protocols, Sessions, Jobs, Storage and More. Your profile, lab shortcuts
and settings all live under **More**.

![](shot:gui-android/home)

## Settings

![](shot:gui-android/settings-appearance)

**Appearance** switches between light, dark or following the system, lets you fix the text size used for session
steps, and can keep the screen on during an active session.

![](shot:gui-android/settings-account)

**Account** shows your profile and lets you change your password.

![](shot:gui-android/settings-api-tokens)

**API Tokens** issues long-lived tokens other devices or scripts can use to call the API directly without signing
in.

## protocols.io

Connect a protocols.io account to browse, import and export protocols with it.

![](shot:gui-android/settings-protocols-io)

## Metadata and vocabularies

**Metadata** sets the default SDRF schema new tables start from, with an optional override for the current
instance.

![](shot:gui-android/settings-metadata)

**Ontology Browser** searches ontology terms, offline or online, and can filter by which databases are enabled.

![](shot:gui-android/settings-ontology-browser)

**Vocabularies** lists every vocabulary a metadata column can use, including ones an administrator added, with how
many terms each has.

![](shot:gui-android/settings-vocabularies)

## Transcription

**Transcription** chooses the engine used to transcribe audio and video annotations: on-device, Whisper, or
server-only, with the spoken language and downloadable Whisper models managed from the same screen.

![](shot:gui-android/settings-transcription)

## Backup & Restore

**Backup & Restore** under **Settings** exports encrypted `.cupcakebackup` archives off your device, restores backups
offline, reconciles restored notebooks with a server, and recovers saved upgrade recovery ZIPs. See
[Backup, restore and recovery]({filename}backup-and-recovery.md) for full walkthroughs.

## Guided tutorials

Use the [guided tutorials]({filename}tutorials.md) to practise in an offline notebook with sample data.

## Open source licenses

In the **More** tab, choose **Help > Open Source Licenses** to see the open source software Cupcake is built with. Select a library to read its version, authors, and full license text. The list is generated from the app's dependencies each time the app is built, so it always matches the version you have installed.
