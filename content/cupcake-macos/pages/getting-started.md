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

**Transcription** sets how audio and video annotations are transcribed.

![](shot:gui-macos/settings-transcription)

## Backup & Restore

**Backup & Restore** exports encrypted `.cupcakebackup` archives off your Mac, restores backups offline, reconciles
restored notebooks with a server, and recovers saved upgrade recovery ZIPs. See
[Backup, restore and recovery]({filename}backup-and-recovery.md) for full walkthroughs.

## Guided tutorials

Use the [guided tutorials]({filename}tutorials.md) to practise in an offline notebook with sample data.

## Open source licenses

In the **Settings** window, choose **Help > Open Source Licenses** to see the open source software Cupcake is built with. Select a library to read its version, authors, and full license text. The list is generated from the app's dependencies each time the app is built, so it always matches the version you have installed.
