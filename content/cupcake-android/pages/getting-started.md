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

## Lab group permissions

**More > Lab Groups** lists your lab groups. On a group you manage, whether you created it or were given Manage,
**Manage Permissions…** below the member list opens a page with one row per member and four toggles:

- **View**: see the group's details and members.
- **Invite**: invite new members.
- **Manage**: change the group's settings and its members' permissions.
- **Process Jobs**: be assigned as staff on the group's instrument jobs. Only site staff can change this one, so it is
  greyed out for other managers.

Tap a toggle to turn it on or off. The change is saved to the server at once. If it can't be saved, for example
when you are offline, the toggle goes back and a message says why. Permissions can only be changed while signed in.

### Pending invitations

On a group you manage, **Pending Invitations** lists the invitations nobody has answered yet, with who sent each one.
**Cancel Invite** withdraws an invitation after you confirm, so the link in that email no longer joins the group.

![](shot:steps-android/lab-group-invitations-01)

## Notifications

The server sends alerts about your storage and instruments: maintenance that is due or completed on an instrument,
approved bookings, and reagents that are running low, have expired or are about to expire. When you have unread
alerts, the **More** tab shows how many. Open **More > Notifications** to see the list.

![](shot:steps-android/notifications-01-inbox)

Unread alerts are in bold with a dot. Choose **All** or **Unread** to filter the list. Tapping an alert marks it as
read, and if it is about an instrument or a reagent, Cupcake opens that item. Go back to return to the list.

![](shot:steps-android/notifications-02-opened)

**Mark All Read** marks the whole list as read. The list shows only alerts from the server: messages other people send
you aren't shown, and **Mark All Read** leaves them unread. Notifications need a connection to the server and appear
only if your server has them turned on.

## Deleted and unavailable records

When something your notebook refers to is deleted on the server, or you lose access to it, Cupcake keeps its last known
name and marks it **Missing** instead of dropping it. A job's project, a session's protocols, a step's reagents and the
instrument on a session's booking show the name with **Missing** next to it, for example "Rab10 antibody ·
Missing", and so do the job and session lists and the top of an instrument, protocol or stored reagent page. Tap the badge to see why. When the server knows who deleted the record, it reads
"Deleted on" with the date and the person; otherwise it says the record is no longer available to you.

![](shot:steps-android/missing-record-badge)

Missing records leave lists and pickers, and their pages offer no editing. Cupcake only marks a record missing during a
sync, after the server confirms it is gone, so working offline never marks anything. If the record comes back or you
get access again, the next sync clears the mark. A stored reagent that moved to a storage location this device has not
opened yet leaves the old location's list until you open the new one.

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
server-only, with the spoken language, downloadable Whisper models and your personal **My Dictation Terms** managed
from the same screen. See [Dictation and Translation]({filename}dictation.md) for choosing an engine, recording in
other languages, translating to English and adding dictation terms.

![](shot:gui-android/settings-transcription)

## Downloads on this device

Whisper models, the Bench Mode language model, the wake-word model and offline ontology data download in a queue on
your phone. Start a download from **Settings** and carry on working: the download keeps going when you leave the
screen or switch to another app, and Android shows its progress in a notification. At most two downloads run at once;
the rest wait their turn.

To see what is downloading, open **More > Async Tasks**. Downloads appear under **On this device**, above the tasks
running on the server. Each download can be paused, resumed or cancelled. A paused download picks up where it stopped.
If a download fails because the connection dropped, Cupcake LIMS tries again on its own, up to three times; after that
it is marked **Failed** and you can retry it.

Downloads larger than 100 MB, such as the Bench Mode language model and the larger Whisper models, wait for Wi-Fi by
default. Turn off **Only on Wi-Fi** on a download to let it use mobile data.

If you record a dictation note while the Whisper model it needs is still downloading, the note waits and is transcribed
on your phone once the download finishes, rather than being sent to the server.

## Backup & Restore

**Backup & Restore** under **Settings** exports encrypted `.cupcakebackup` archives off your device, restores backups
offline, reconciles restored notebooks with a server, and recovers saved upgrade recovery ZIPs. See
[Backup, restore and recovery]({filename}backup-and-recovery.md) for full walkthroughs.

## Guided tutorials

Use the [guided tutorials]({filename}tutorials.md) to practise in an offline notebook with sample data.

## FOSS version

The FOSS version of Cupcake is built without Google Play Services or prebuilt closed-source libraries. It is not yet
available on F-Droid; for now you build it from the source code with `./gradlew assembleFossRelease`. It uses ZXing
for barcode and QR scanning and Tesseract for Bench Mode instrument display OCR. The first time you run OCR in the FOSS
build, Cupcake performs a one-time ~4 MB download of Tesseract English data (`eng.traineddata`, Apache-2.0) from GitHub
(`tesseract-ocr/tessdata_fast` 4.1.0, verified by SHA-256), so an internet connection is needed on first use.

Compared to the Google Play version, the FOSS build leaves out these four features and hides their controls:

- **Wear OS watch sync** (pinning sessions or pushing Bench Mode updates to a watch)
- **On-device translation** to English when recording non-English audio notes
- **On-device wake-word spotting** in Bench Mode
- **Downloadable MediaPipe language model** (free-form Bench Mode narration still works using the built-in structured
  parser)

## Open source licenses

In the **More** tab, choose **Help > Open Source Licenses** to see the open source software Cupcake is built with. Select a library to read its version, authors, and full license text. The list is generated from the app's dependencies each time the app is built, so it always matches the version you have installed.
