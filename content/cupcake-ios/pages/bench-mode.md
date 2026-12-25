Title: Hands-Free Bench Mode
Order: 08
Summary: Running protocols hands-free with on-device voice commands, optional on-device SLM multi-entity narration, Bluetooth Low Energy (BLE) lab instruments, instrument display OCR and continuous WebVTT streams, offline wake word, Bluetooth headsets, HID keypads, and customizable audio feedback.

**Bench Mode** turns an active protocol session into a high-contrast, single-step workspace designed for gloved or
hands-busy work at the bench. Everything runs on-device without a network connection: step navigation, countdown timers,
step notes, variations, reagent reservations, and SDRF metadata edits write locally and sync automatically when you
reconnect.

## Opening Bench Mode

1. Open an active session (see [Sessions]({filename}sessions.md)) and tap the **Bench Mode** microphone button in the
   top toolbar. Your iPhone or iPad screen stays awake automatically while Bench Mode is open.

    ![](shot:steps-ios/bench-01-open)

2. Tap the microphone button at the bottom to speak a command, type a command directly, open Instrument OCR or **Bench
   Scan Stand**, or tap the camera button to attach a step photo. On iPhone, **Check Off** and the previous and next step
   buttons sit in the bottom panel, just above the microphone button. On iPad they sit next to the step title, and in
   Focus Mode on iPhone they sit under it.

## Focus Mode

Focus Mode strips Bench Mode down to the current step for gloved, eyes-busy work. It hides the status card, recent
step notes and the command log, and replaces the bottom controls with one large **Speak** button.

![](shot:steps-ios/bench-focus-mode)

- Turn it on or off with the viewfinder button in the top toolbar, the **Focus Mode** switch in the controls menu, or
  the `F23` key on a keyboard, keypad or foot pedal.
- **Check Off** and the previous and next step buttons sit under the step title.
- Tap the keyboard button next to **Speak** to type a command instead. The command field also appears by itself if
  speech recognition stops working.
- Focus Mode stays on the next time you open Bench Mode, until you turn it off.

## Voice and deterministic commands

Cupcake parses spoken and typed commands locally using a deterministic grammar and fuzzy matching against your active
protocol's reagents, cached Favourites, and offline ontologies.

| Category | Example Commands | Offline Action |
|---|---|---|
| Navigation | *"Next step"*, *"Previous step"*, *"Go to step 4"*, *"Read step"*, *"Read reagents"* | Moves the active step or reads it aloud |
| Timers | *"Start timer"*, *"Pause timer"*, *"Reset timer"* | Controls the active step's preset timer and schedules local alerts |
| Notes & Media | *"Note: culture fully opaque in the morning"*, *"Take photo"*, *"Record audio"* | Appends a local step annotation or opens capture |
| Instrument OCR | *"Read balance"*, *"Read pH"*, *"Read temperature"*, *"Read display"*, *"Start OCR stream"*, *"Record pH"* | Opens on-device display OCR (static snapshot or continuous WebVTT stream) with matching ROI preset |
| BLE Lab Sensors | *"Connect sensor"*, *"Connect balance"*, *"Pair pH meter"*, *"Log sensor reading"* | Opens BLE Lab Sensors or logs the connected instrument's live reading into the active step |
| Variations | *"Variation: shaken at 200 rpm instead of 180"* | Proposes a step variation for confirmation |
| Inventory | *"Used 20 micrograms of Trypsin (MS Grade)"* | Matches a stored reagent and proposes reserving stock |
| SDRF Metadata | *"Set instrument to Orbitrap Velos"* | Resolves via cached Favourites or offline ontology terms |
| Calculators | *"Molarity 50 millimolar Tris in 100 milliliters"* | Computes mass and reads the result back |
| Control | *"Confirm"*, *"Cancel"*, *"Undo last"* | Approves, cancels, or undoes the latest bench action |

1. Running a note or timer command updates the active step immediately and records every utterance and action under
   **Voice & Command Log**.

    ![](shot:steps-ios/bench-02-command-timer)

2. State-changing commands such as variations, reagent reservations, and metadata edits pause with a **Confirm / Cancel**
   banner so nothing alters your lab record unintentionally. Speak *"Confirm"*, press the confirm hotkey, or tap
   **Confirm** to commit.

    ![](shot:steps-ios/bench-03-confirmation)

## Free-Form Multi-Entity Narration (On-Device SLM, Experimental)

> **Experimental:** On-device SLM narration is opt-in and under active refinement. Extracted actions apply to the active
> step only (no cross-step references, navigation, camera, or OCR chaining), timer actions strictly control the active
> step's preset timer (no custom timer durations; untimed steps display a warning and preserve the clause as a note),
> and spoken quantities are not automatically unit-converted against stored stock units. Always review every proposed
> item before tapping **Confirm**.

For complex observations that span multiple actions in a single sentence, turn on **Free-Form SLM Narration
(Experimental)** from the top-right Bench Mode controls menu or **Settings > Transcription > Bench Mode On-Device SLM
(Experimental)**.

For example, dictating:

> *"Used 450 microliters of lysis buffer instead of 500, pH was 7.42, starting incubation on ice."*

produces a single validated proposal containing:

- A step-linked **reagent reservation** (`450 µL` of *Lysis Buffer*, matched against cached stored reagents),
- A **protocol variation** recording the deviation (`450 µL instead of 500`),
- A **step observation note** (`pH was 7.42`), and
- Starting the active step's **preset step timer** (`incubation on ice`).

Key safety and privacy guarantees:

- **100% on-device**: On iOS 26+ devices with Apple Intelligence enabled, Cupcake uses native **Apple Foundation Models**
  guided generation locally. On older OS versions or devices where Apple Foundation Models is unavailable, Cupcake falls
  back automatically to its built-in **Structured Multi-Clause Parser**.
- **Instant deterministic path**: Single-intent commands and safety commands (*"Confirm"*, *"Cancel"*, *"Undo"*) always
  bypass the SLM and execute immediately.
- **Explicit multi-item confirmation**: Every SLM proposal opens a checklist **Confirm / Cancel** card displaying the
  active engine badge, your verbatim transcript, any unmatched reagent or metadata warnings, and individual checkboxes so
  you can exclude specific items before committing offline. Your verbatim transcript is preserved in action notes,
  variation annotations, and **Voice & Command Log**.

![](shot:steps-ios/bench-10-slm-proposal)

## Instrument Display OCR and Continuous WebVTT Streams

Tap the viewfinder icon (**Instrument OCR**) in Bench Mode, or say a command such as *"Read balance"*, *"Read pH"*, or
*"Record pH"*, to read digital lab displays completely offline with on-device Apple Vision.

### Static Display Capture

1. Choose **Static Display** and pick an instrument preset (**Single Display**, **Balance**, **pH + Temp**,
   **Incubator**, or **Spectrophotometer / OD**). Drag or resize up to three color-coded Region of Interest (ROI) boxes over the
   numeric readouts you want to capture.
2. Point a live camera (built-in or connected external USB UVC / Continuity camera) at the screen, or switch **Source**
   to **Photo / Video** to import an existing image.
3. Tap **Read Display**. Cupcake runs on-device preprocessing for backlit LCDs, dark LED panels, and 7-segment displays,
   warns you if the frame appears blurry, repairs common OCR confusions, parses numeric values and SI units, and speaks
   the detected reading aloud.
4. Edit the formatted reading if needed and tap **Save Note + Proof Image** to attach both a structured step note and
   the cropped proof image to the current step.

![](shot:steps-ios/bench-06-ocr-static)

### Continuous Stream to WebVTT

For titrations, temperature ramps, or equilibration runs, switch to **Stream -> WebVTT** to record a video annotation
whose built-in WebVTT subtitle track logs time-aligned instrument readings:

- **Recording Mode & Interval**: Choose **Standard Video** (1s to 10s sampling) for short runs or **Time-Lapse** (10s to
  60s sampling) for multi-hour monitoring without filling device storage.
- **Cue Emission & Flicker Filtering**: Choose **On Change Only** (extending each cue until the reading changes) or
  **Every Interval**. A temporal consensus filter rejects transient single-frame LCD/LED flicker before emitting cues.
- **Camera & Feed Quality**: Select any built-in or external USB/Continuity camera and manually pick the live feed
  quality (**Standard (720p)**, **High (1080p)**, or **Maximum**). Both selectors lock while a stream is actively
  recording.
- **Offline Video Import**: Switch **Source** to **Photo / Video** and tap **Analyze Video -> WebVTT** to extract
  synchronized OCR captions from an existing `.mp4` or `.mov` recording.
- **Caption Editing & CSV Export**: Saved streams store the video and WebVTT track as a standard `video` step annotation
  that syncs offline through the queue. Open the annotation in the session timeline to edit cues in the built-in Caption
  Editor or tap **Export OCR CSV** to share a spreadsheet-ready `start_s,end_s,<ROI labels...>` table, with one column
  per Region of Interest (for example `pH`, `Temp`).

![](shot:steps-ios/bench-07-ocr-stream)

## Bluetooth Low Energy (BLE) Lab Instruments

Connect Bluetooth Low Energy lab instruments directly from Bench Mode to stream and log measurements offline without
manual transcription. Choose **BLE Lab Sensors** from the top-right Bench Mode controls menu, or say *"Connect sensor"*,
*"Connect balance"*, or *"Pair pH meter"*.

### Supported GATT profiles and serial UART instruments

- **Bluetooth SIG standard profiles**: Weight Scale (`0x181D` / `0x2A9D`, SI 5 g resolution and Imperial), Health
  Thermometer (`0x1809` / `0x2A1C`, IEEE-11073 FLOAT in °C or °F), and Environmental Sensing (`0x181A` / `0x2A6E`
  temperature, `0x2A6F` humidity, `0x2A6D` pressure).
- **Generic ASCII serial / UART BLE instruments**: Nordic UART Service (NUS, `6E400001-...`), HM-10 (`0xFFE0` /
  `0xFFE1`), and Microchip Transparent UART (`49535343-...`), covering RS-232-to-BLE serial bridges attached to lab
  balances or benchtop meters as well as open-hardware microcontroller sensors transmitting plain ASCII value/unit
  lines. Fragmented 20-byte BLE packets are reassembled automatically, and when the adapter exposes a serial RX write
  characteristic you can tap **Request Reading (Serial Poll)** to send an active poll command (`S\r\n`).
- **Proprietary BLE instruments**: Commercial BLE lab devices that use undocumented vendor-specific GATT UUIDs or
  require a manufacturer SDK are not supported directly over BLE. For those instruments, either connect them via an
  ASCII RS-232/UART BLE bridge or use **Instrument Display OCR** to read their screen directly.

### Connecting and logging readings

1. Tap **Scan** to discover nearby lab instruments advertising supported GATT services, or toggle **Show all nearby BLE
   devices** to connect to adapters advertising custom or unnamed services.
2. Select an instrument to view live readouts with a **Stable / Unstable** badge. Tap **Log Reading to Step** to append
   a snapshot note (`[BLE · <device>] <reading>`) offline to the active step (syncing automatically through the outbox).
3. For time-series monitoring, tap **Start Log** under **Continuous Stream Logging**, then **Stop & Save** when done to
   append a min/max/count summary note (`[BLE Stream · <device>] ...`) and share a timestamped CSV via **Export BLE
   Readings CSV**.

![](shot:steps-ios/bench-11-ble-sensors)

4. While connected, the instrument's latest reading stays visible inside Bench Mode's live status card with a quick
   **Log** button, and you can say *"Log sensor reading"* at any time to capture the current reading hands-free.

![](shot:steps-ios/bench-12-ble-live-logged)

## Continuous 2D Scan Stand and Bench Action QR Cards

Tap the QR scanner icon in Bench Mode (or choose **Continuous Scan Stand** from the top-right controls menu) to keep
the camera continuously scanning barcodes and 2D QR / DataMatrix labels with a 2.5-second per-payload cooldown:

- **Reagent bottles and cryovials**: Scanning a cached stored reagent's 1D/2D barcode, web Share URL, or
  `cupcake://reagent/<id>` label announces the reagent aloud, calculates the remaining quantity needed if it matches the
  active step's required reagents, and presents an inline **Confirm / Cancel** banner to record a session- and
  step-linked `ReagentAction` offline.
- **Unmatched barcodes**: If a scanned barcode is not in local inventory, the stand offers one-tap **Register New**
  (pre-filling the barcode) or **Bind to Existing** to attach it to an existing stored reagent.
- **Bench Action QR cards**: Hold any printed Bench Action QR card in view for zero-battery, noise-immune control in
  loud rooms: `cupcake://action/next-step`, `prev-step`, `timer-toggle`, `take-photo`, `start-note`, `read-display`,
  `confirm`, and `cancel`.

![](shot:steps-ios/bench-08-scan-stand)

### Printing the Bench Action QR Deck

Open **Print / Export Bench QR Deck** from the Bench Mode controls menu (or from **Settings > Transcription**) to
generate a single US Letter PDF sheet containing all 8 labeled Bench Action QR cards, ready to print or share.

![](shot:steps-ios/bench-09-qr-deck)

### Passive NFC tap-to-act

On NFC-capable iPhones, choose **Scan NFC Tag** from the top-right controls menu (or tap a background-readable tag
while Bench Mode is open) to trigger context-aware actions without leaving your active step:

- **Reagent tag**: Announces the stored reagent aloud, calculates the remaining quantity needed for the active step if
  matched, and opens a **Confirm / Cancel** banner for a session- and step-linked reagent reservation.
- **Instrument tag**: Looks up the cached instrument and proposes setting an editable `comment[instrument]` SDRF
  metadata column (using the instrument's specification or offline PSI-MS ontology term) with **Confirm / Cancel**.
- **Storage tag**: Announces the storage location and logs the scan in **Voice & Command Log**.
- **Bench Action tag**: Any tag encoded with `cupcake://action/<name>` runs that bench command immediately.

If an external `cupcake://` link arrives while Bench Mode is open (for example from a message or the system camera),
Cupcake prompts whether to **Open** that reagent, storage location, or instrument (leaving Bench Mode, which you can
re-open from the session) or **Treat as Bench Mode Scan**. Direct NFC tag scans inside Bench Mode skip this prompt and
act immediately.

## Customizing feedback and noise handling in Bench Mode

Tap the speaker icon in the top-right corner of Bench Mode to adjust audio feedback and wake-word sensitivity without
leaving your step:

- **Audio Feedback**: Choose **Full Readback** (spoken confirmations plus chimes), **Earcons Only** (short audio chimes
  without speech, ideal in shared labs), or **Quiet** (visual status only).
- **Wake Word**: Toggle hands-free wake-word listening on or off once the offline model is downloaded.
- **Wake Sensitivity**: Switch between **Quiet Room**, **Normal Lab**, and **Noisy Fume Hood** to balance responsiveness
  against fume hood or centrifuge background noise.
- **Free-Form SLM Narration (Experimental)**: Toggle opt-in multi-entity narration parsing on or off during a session.
- **BLE Lab Sensors**: Scan, connect, and stream readings from standard Bluetooth SIG sensors and generic ASCII serial UART BLE adapters.
- **Sync to Apple Watch**: Manually push the latest Bench Mode session snapshot (active session plus pinned sessions) to your paired Apple Watch.

![](shot:steps-ios/bench-04-controls-menu)

## Apple Watch Companion (Standalone Offline Bench Control)

When you step into a cleanroom, biosafety cabinet, cold room, or fume hood where you cannot carry your iPhone or iPad,
the **Cupcake Apple Watch** companion app lets you continue running your active protocol independently from your wrist
and sync everything back automatically once your iPhone is in range again.

### Caching sessions on Apple Watch

To keep watch storage lean and sync instant, Cupcake enforces a **4-session cache limit** on Apple Watch:

- **Automatic active session**: Opening any session in Bench Mode on iPhone automatically pushes that session's latest
  snapshot to Apple Watch.
- **Up to 3 pinned sessions**: Open any session on iPhone, tap **View Options** in the toolbar, and turn on
  **Pin to Apple Watch**. You can also tap **Sync to Apple Watch** from Bench Mode's controls
  menu at any time to push an immediate update.

![](shot:steps-ios/bench-13-watch-pin-ios)

On Apple Watch, the home screen displays your live status (**iPhone Connected** or **Offline Standalone**), a badge
showing any **queued offline actions** waiting to sync back, the last cached timestamp, and your pinned and active
sessions.

![](shot:steps-ios/bench-14-watch-sessions)

### Preset step timers, instructions, and offline actions

Open any cached session on Apple Watch to work through your protocol hands-free:

- **Preset step timers with wrist haptics**: Steps with a protocol-defined duration display a countdown timer card at
  the top of the screen with **Start / Pause** (supporting watchOS 11 **Double Tap** via primary action) and **Reset**.
  Timers strictly use each step's preset duration (no custom timer durations), fire silent wrist haptics and local
  watchOS completion alerts even while disconnected from iPhone, and reconcile wall-clock timestamps when reconnected.
- **Digital Crown instructions and step navigation**: Scroll with the Digital Crown to read plain-text step instructions
  with resolved reagent quantities, and tap the previous/next buttons to advance steps.

![](shot:steps-ios/bench-15-watch-step-timer)

- **Step reagents (reserve stock)**: Tap **Reagents** to inspect each attached reagent's required quantity, cached
  current stock, and full storage location breadcrumb, then tap **Reserve** and confirm to queue a step-linked
  `ReagentAction` offline.

![](shot:steps-ios/bench-16-watch-reagents)

- **Offline voice memos with automatic iPhone transcription**: Tap **Voice Memo** to record `.m4a` audio directly on
  Apple Watch while disconnected. Once your iPhone is back in range, the audio file transfers in the background and is
  automatically transcribed on-device into the active step's annotations and outbox.

![](shot:steps-ios/bench-17-watch-voice-memo)

- **Watch-direct BLE GATT lab sensors**: Tap **BLE Sensor** inside any step on Apple Watch to scan and connect directly
  over CoreBluetooth to standard Bluetooth SIG instruments (Weight Scale, Health Thermometer, Environmental Sensing) or
  generic serial UART BLE adapters (Nordic UART, HM-10, Transparent UART) while your iPhone is outside the lab. View live
  readings in a compact banner at the top of the step, tap **Log Reading** for a timestamped snapshot, or record a
  continuous sensor stream; every logged reading queues offline in the watch outbox and syncs to your iPhone on
  reconnect.

![](shot:steps-ios/bench-18-watch-ble-sensor)

- **Quick notes, variations, and read-only info**: Tap **Quick Note** to log preset bench phrases or dictate/scribble a
  note (with a confirmation dialog when **Mark as Variation** is enabled), or tap **Notes & Info** to review recent step
  notes and cached session metadata. All offline mutations are stored in an append-only watch outbox and replayed
  idempotently to iPhone and onward to your Cupcake server on reconnect.
- **Smart Stack & Watch Face Complications**: Add the **Bench Step & Timer** widget to your Apple Watch Smart Stack or
  watch face (rectangular, circular gauge, corner, and inline complications) to see your active protocol step and live
  preset countdown timer at a glance. Tapping the complication jumps directly into that cached session.

## Hardware triggers, hotkeys, and shortcuts

In loud rooms where continuous voice listening is impractical, you can drive Bench Mode with physical triggers:

- **Bluetooth headset or earbud button**: Pressing play/pause on a connected headset starts or stops command listening
  hands-free through a lapel or bone-conduction microphone.
- **USB or Bluetooth HID hotkeys**: Connect any keyboard, compact portable keypad, programmable macro pad, or foot pedal
  configured to send standard keystrokes:

| Hotkey | Action |
|---|---|
| `Left Arrow` / `Right Arrow` | Previous / Next step |
| `Space` or `Return` | Start / Stop voice command listening |
| `T` | Start / Pause current step timer |
| `C` | Confirm pending mutation |
| `Escape` | Cancel pending mutation |

- **iPhone Action Button and Shortcuts**: Cupcake exposes offline App Shortcuts (*Start Cupcake Timer*, *Log Cupcake
  Note*, and *Reserve Cupcake Reagent*) that you can bind to the Action Button or invoke via Siri while offline.

## Setting up offline wake word, on-device SLM, and dictation terms

Open **Settings > Transcription**:

1. Under **Bench Mode Wake Word**, tap **Download** beside **Offline Wake-Word Model** to fetch the on-device
   `sherpa-onnx` GigaSpeech keyword-spotting model (~5 MB extracted on device, no cloud calls).
2. Turn on **Enable Wake Word in Bench Mode**. Wake-word listening stays scoped to Bench Mode, automatically pauses
   while you dictate or while TTS is speaking, and resumes after a short cooldown.
3. Edit **Wake Phrase** to change the trigger from **Hey Cupcake** to any English phrase (or comma-separated phrases)
   without retraining the model, and pick your default **Sensitivity** preset.
4. Under **Bench Mode On-Device SLM (Experimental)**, check the active engine status (**Apple Foundation Models** on
   supported devices or **Multi-Clause Parser** fallback) and toggle **Enable Free-Form Multi-Entity Narration**.
5. Add lab jargon, protein names, or reagent abbreviations under **My Dictation Terms**. Cupcake combines those terms
   with the session's project and protocol terms, the active protocol's step text and reagents, and cached Favourite
   display names to prime on-device recognition (see [Dictation and Translation]({filename}dictation.md)).

![](shot:steps-ios/bench-05-settings)
