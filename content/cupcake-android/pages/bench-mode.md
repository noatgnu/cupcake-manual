Title: Hands-Free Bench Mode
Order: 10
Summary: Running protocols hands-free on Android with on-device voice commands, optional downloadable MediaPipe SLM multi-entity narration, Bluetooth Low Energy (BLE) lab instruments, instrument display OCR and continuous WebVTT streams, offline wake word, Bluetooth headsets, HID keypads, and customizable audio feedback.

**Bench Mode** turns an active protocol session into a high-contrast, single-step workspace built for gloved or
hands-busy work at the bench. Everything runs on-device without a network connection: step navigation, countdown timers,
step notes, variations, reagent reservations, and SDRF metadata edits write locally to Room and sync automatically through
the outbox when you reconnect.

## Opening Bench Mode

1. Open an active session (see [Sessions]({filename}sessions.md)) and tap the **Bench Mode** microphone button in the
   top app bar. Your device screen stays awake automatically while Bench Mode is open.

    ![](shot:steps-android/bench-01-open)

2. Tap the microphone button at the bottom to speak a command, type a command directly, open Instrument OCR or **Bench
   Scan Stand**, or tap the camera button to capture a step photo. On a phone, **Mark Step Done** and the previous and
   next step buttons sit in the bottom panel, just above the microphone button. On a tablet, and in Focus Mode, they
   sit next to the step title.

## Voice and deterministic commands

Cupcake LIMS parses spoken and typed commands locally using a deterministic grammar and fuzzy matching against your
active protocol's reagents, cached Favourites, and offline ontologies.

| Category | Example Commands | Offline Action |
|---|---|---|
| Navigation | *"Next step"*, *"Previous step"*, *"Go to step 4"*, *"Read step"*, *"Read reagents"* | Moves the active step or reads it aloud |
| Timers | *"Start timer"*, *"Pause timer"*, *"Reset timer"* | Controls the active step's preset timer and schedules local alerts |
| Notes & Photos | *"Note: culture fully opaque in the morning"*, *"Take photo"* | Appends a local step note or launches camera capture |
| Instrument OCR | *"Read balance"*, *"Read pH"*, *"Read temperature"*, *"Read display"*, *"Start OCR stream"*, *"Record pH"* | Opens on-device display OCR (static snapshot or continuous WebVTT stream) with matching ROI preset |
| BLE Lab Sensors | *"Connect sensor"*, *"Connect balance"*, *"Pair pH meter"*, *"Log sensor reading"* | Opens BLE Lab Sensors or logs the connected instrument's live reading into the active step |
| Variations | *"Variation: shaken at 200 rpm instead of 180"* | Proposes a step variation for confirmation |
| Inventory | *"Used 20 micrograms of Trypsin (MS Grade)"* | Matches a stored reagent and proposes reserving stock |
| SDRF Metadata | *"Set instrument to Orbitrap Velos"* | Resolves via cached Favourites or offline ontology terms |
| Calculators | *"Molarity 50 millimolar Tris in 100 milliliters"* | Computes mass and reads the result back |
| Control | *"Confirm"*, *"Cancel"*, *"Undo last"* | Approves, cancels, or undoes the latest bench action |

1. Running a note or timer command updates the active step immediately and records every utterance and outcome under
   **Voice & Command Log**.

    ![](shot:steps-android/bench-02-command-timer)

2. State-changing commands such as variations, reagent reservations, and metadata edits pause with a **Confirm / Cancel**
   card so nothing alters your notebook unexpectedly. Say *"Confirm"*, press the confirm hotkey, or tap **Confirm** to
   commit.

    ![](shot:steps-android/bench-03-confirmation)

## Free-Form Multi-Entity Narration (On-Device SLM, Experimental)

> **Experimental:** On-device SLM narration is opt-in and under active refinement. Extracted actions apply to the active
> step only (no cross-step references, navigation, camera, or OCR chaining), timer actions strictly control the active
> step's preset timer (no custom timer durations; untimed steps display a warning and preserve the clause as a note),
> and spoken quantities are not automatically unit-converted against stored stock units. Loading a ~1.6 GB `.task` model
> also requires sufficient device RAM; lower-memory devices automatically fall back to the built-in multi-clause parser.
> Always review every proposed item before tapping **Confirm**.

For complex multi-clause bench dictation, turn on **Free-Form SLM Narration (Experimental)** from the top-right Bench
Mode controls menu or **More > Transcription > Bench Mode On-Device SLM (Experimental)**.

For example, speaking or typing:

> *"Used 450 microliters of lysis buffer instead of 500, pH was 7.42, starting incubation on ice."*

produces a single validated proposal containing:

- A step-linked **reagent reservation** (`450 µL` of *Lysis Buffer*, matched locally against cached stored reagents),
- A **protocol variation** recording the deviation (`450 µL instead of 500`),
- A **step observation note** (`pH was 7.42`), and
- Starting the active step's **preset step timer** (`incubation on ice`).

Key safety and privacy guarantees:

- **100% on-device with MediaPipe LLM Inference**: Download the optional Apache-2.0 **Qwen 2.5 1.5B Instruct (Q8, ~1.6 GB)**
  `.task` model directly from **More > Transcription**, or import a local MediaPipe `.task` / `.bin` model file from
  device storage. When no model file is installed (or if a model emits invalid JSON), Cupcake LIMS falls back
  automatically to its built-in **Structured Multi-Clause Parser**.
- **Instant deterministic path**: Single-intent commands and safety commands (*"Confirm"*, *"Cancel"*, *"Undo"*) always
  bypass the SLM and execute immediately.
- **Explicit multi-item confirmation**: Every proposal renders a checklist **Confirm / Cancel** card with an engine
  badge, your verbatim transcript, any unmatched reagent or metadata column warnings, and checkboxes to include or
  exclude individual items before committing locally to Room and the outbox. Your verbatim transcript is preserved in
  action notes, variation annotations, and **Voice & Command Log**.

![](shot:steps-android/bench-10-slm-proposal)

## Instrument Display OCR and Continuous WebVTT Streams

Tap the viewfinder icon (**Instrument OCR**) in Bench Mode, or say a command such as *"Read balance"*, *"Read pH"*, or
*"Record pH"*, to read digital instrument displays completely offline using bundled on-device ML Kit text recognition
and a deterministic 7-segment decoder.

### Static Display Capture

1. Choose **Static Display** and select an instrument preset (**Single Display**, **Balance**, **pH + Temp**,
   **Incubator**, or **Spectrophotometer / OD**). Drag or resize up to three color-coded Region of Interest (ROI) boxes over the
   display readouts.
2. Aim the built-in camera or a connected external camera at the instrument, or switch to **Import Photo / Video** to
   load an image from storage.
3. Tap **Read Display**. Cupcake LIMS preprocesses backlit LCDs, dark LEDs, and 7-segment readouts on-device, flags
   blurry frames, repairs common OCR confusions, parses numeric values and SI units, and speaks the reading aloud.
4. Review or edit the formatted text and tap **Save Note + Proof Image** to save both a structured step note and the
   cropped proof image locally to Room (syncing automatically through the outbox).

![](shot:steps-android/bench-06-ocr-static)

### Continuous Stream to WebVTT

For titrations, temperature ramps, or equilibration runs, switch to **Stream -> WebVTT** to record a video annotation
whose built-in WebVTT subtitle track logs time-aligned instrument values:

- **Recording Mode & Interval**: Choose **Standard Video** (1s to 10s sampling) for full-motion video or **Time-Lapse**
  (10s to 60s sampling) for extended multi-hour runs with minimal storage overhead.
- **Cue Emission & Flicker Filtering**: Choose **On Change Only** (merging steady intervals into single cues) or **Every
  Interval**. A temporal consensus filter discards single-frame LCD/LED flicker before writing cues.
- **Camera & Feed Quality**: Select the active camera lens (including external Camera2/UVC cameras where supported) and
  manually pick the CameraX feed resolution (**Standard (720p)**, **High (1080p)**, or **Maximum**). Both controls lock
  while recording is active.
- **Offline Video Analysis**: Switch to **Import Photo / Video** and tap **Analyze Video -> WebVTT** to extract
  time-aligned OCR captions from an existing `.mp4` clip.
- **Caption Editing & CSV Export**: Saved streams store the video and WebVTT transcription as a standard `video` step
  annotation. Open it from the session detail timeline to review the OCR badge, edit captions, or tap **Export OCR CSV**
  to share a `start_s,end_s,<ROI labels...>` file, with one column per Region of Interest (for example `pH`, `Temp`).

![](shot:steps-android/bench-07-ocr-stream)

## Bluetooth Low Energy (BLE) Lab Instruments

Connect Bluetooth Low Energy lab instruments directly from Bench Mode to stream and log measurements offline into Room
(syncing automatically through the outbox). Choose **BLE Lab Sensors** from the top-right Bench Mode controls menu, or
say *"Connect sensor"*, *"Connect balance"*, or *"Pair pH meter"*.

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

1. Tap **Scan** (granting Bluetooth permissions when prompted on Android 12+ with `neverForLocation`) to discover nearby
   lab instruments advertising supported GATT services, or toggle **Show all nearby BLE devices** to connect to adapters
   advertising custom or unnamed services.
2. Select an instrument to view live readouts with a **Stable / Unstable** badge. Tap **Log Reading to Step** to append
   a snapshot note (`[BLE · <device>] <reading>`) offline to the active step.
3. For time-series monitoring, tap **Start Log** under **Continuous Stream**, then **Stop & Save** when done to append a
   min/max/count summary note (`[BLE Stream · <device>] ...`) and share a timestamped CSV via **Export BLE Readings
   CSV**.

![](shot:steps-android/bench-11-ble-sensors)

4. While connected, the instrument's latest reading stays visible inside Bench Mode's live status card with a quick
   **Log** button, and you can say *"Log sensor reading"* at any time to capture the current reading hands-free.

![](shot:steps-android/bench-12-ble-live-logged)

## Continuous 2D Scan Stand and Bench Action QR Cards

Tap the QR scanner icon in Bench Mode (or choose **Continuous Scan Stand** from the top-right controls menu) to keep
the camera continuously scanning 1D barcodes, QR codes, and DataMatrix labels offline with bundled ML Kit and a
2.5-second per-payload cooldown:

- **Reagent bottles and cryovials**: Scanning a cached stored reagent's barcode, web Share URL, or
  `cupcake://reagent/<id>` label announces the reagent aloud, calculates the remaining quantity needed if it matches the
  active step's reagents, and shows an inline **Confirm / Cancel** card to log a session- and step-linked
  `ReagentAction` offline.
- **Unmatched barcodes**: Offers one-tap **Register New** (pre-filling the barcode) or **Bind Existing** to attach the
  barcode to an existing cached stored reagent.
- **Bench Action QR cards**: Hold any printed Bench Action QR card in view for zero-battery, noise-immune control in
  loud rooms: `cupcake://action/next-step`, `prev-step`, `timer-toggle`, `take-photo`, `start-note`, `read-display`,
  `confirm`, and `cancel`.

![](shot:steps-android/bench-08-scan-stand)

### Printing the Bench Action QR Deck

Choose **Print / Export Bench QR Deck (PDF)** from the Bench Mode controls menu (or from **More > Transcription**) to
generate a formatted US Letter PDF sheet containing all 8 labeled Bench Action QR cards, ready to share or print via
Android Print.

![](shot:steps-android/bench-09-qr-deck)

### Passive NFC tap-to-act

While Bench Mode is open on an Android device with NFC enabled, foreground dispatch routes tapped passive NDEF tags
straight into your active step without navigating away:

- **Reagent tag**: Announces the stored reagent aloud, calculates the remaining quantity needed for the active step if
  matched, and displays a **Confirm / Cancel** card for a session- and step-linked reagent reservation.
- **Instrument tag**: Looks up the cached instrument and proposes setting an editable `comment[instrument]` SDRF
  metadata column (using the instrument's stored specification or offline PSI-MS ontology term) with **Confirm / Cancel**.
- **Storage tag**: Announces the storage location and records the scan in **Voice & Command Log**.
- **Bench Action tag**: Any tag encoded with `cupcake://action/<name>` executes that bench command immediately.

If an external `cupcake://` link arrives while Bench Mode is open (for example from a chat app or the system camera),
Cupcake LIMS prompts whether to **Open** that reagent, storage location, or instrument (pushing it onto the back stack
so **Back** returns to your live Bench Mode session) or **Treat as Bench Mode Scan**. Physical NFC tag taps while Bench
Mode is active skip this prompt and act immediately.

## Customizing feedback and noise handling in Bench Mode

Tap the speaker icon in the top-right corner of Bench Mode to adjust audio feedback and wake-word sensitivity while
staying on your current step:

- **Audio Feedback**: Choose **Full Readback** (spoken confirmations plus chimes), **Earcons Only** (short tones without
  speech, useful in shared labs), or **Quiet** (visual feedback only).
- **Wake Word**: Toggle hands-free wake-word listening on or off once the offline model is downloaded.
- **Wake Sensitivity**: Switch between **Quiet Room**, **Normal Lab**, and **Noisy Fume Hood** to adapt to background
  equipment noise.
- **Free-Form SLM Narration (Experimental)**: Toggle opt-in multi-entity narration parsing on or off during a session.
- **BLE Lab Sensors**: Scan, connect, and stream readings from standard Bluetooth SIG sensors and generic ASCII serial UART BLE adapters.
- **Sync to Wear OS Watch**: Manually push the latest Bench Mode session snapshot (active session plus pinned sessions) to your paired Wear OS watch.

![](shot:steps-android/bench-04-controls-menu)

## Wear OS Companion (Standalone Offline Bench Control)

When you step into a cleanroom, biosafety cabinet, cold room, or fume hood where you cannot carry your Android phone
or tablet, the **Cupcake Wear OS** companion app lets you continue running your active protocol independently from your
wrist and sync everything back automatically once your phone is back in range.

### Caching sessions on Wear OS

To keep watch storage lean and sync instant, Cupcake LIMS enforces a **4-session cache limit** on Wear OS:

- **Automatic active session**: Opening any session in Bench Mode on your Android phone automatically pushes that
  session's latest snapshot to your paired Wear OS watch over the Wearable Data Layer.
- **Up to 3 pinned sessions**: Open any session on your phone, tap **View options** in the top bar, and turn on
  **Pin to Wear OS watch**. You can also tap **Sync to Wear OS Watch** from Bench Mode's
  controls menu at any time to push an immediate update.

![](shot:steps-android/bench-13-wear-pin-android)

On your Wear OS watch, the home screen displays your live status (**Phone Connected** or **Offline Standalone**), a badge
showing any **queued offline actions** waiting to sync back, the last cached timestamp, and your pinned and active
sessions.

![](shot:steps-android/bench-14-wear-sessions)

### Preset step timers, instructions, and offline actions

Open any cached session on your Wear OS watch to work through your protocol hands-free:

- **Preset step timers with wrist haptics**: Steps with a protocol-defined duration display a countdown timer card at
  the top of the screen with **Start / Pause** and **Reset**. Timers strictly use each step's preset duration (no custom
  timer durations), fire silent wrist vibrations and local Wear OS completion alerts even while disconnected from your
  phone, and reconcile wall-clock timestamps on reconnect.
- **Rotary scrolling instructions and step navigation**: Scroll with the watch crown/bezel or touch to read plain-text
  step instructions with resolved reagent quantities, and tap the previous/next buttons to advance steps.

![](shot:steps-android/bench-15-wear-step-timer)

- **Step reagents (reserve stock)**: Tap **Reagents** to inspect each attached reagent's required quantity, cached
  current stock, and full storage location breadcrumb, then tap **Reserve** and confirm to queue a step-linked
  `ReagentAction` offline.

![](shot:steps-android/bench-16-wear-reagents)

- **Offline voice memos with automatic phone transcription**: Tap **Voice Memo** to record `.m4a` audio directly on your
  Wear OS watch while disconnected. Once your phone is back in range, the audio file transfers over the Wearable Channel
  API and is automatically transcribed on-device into the active step's annotations and outbox.

![](shot:steps-android/bench-17-wear-voice-memo)

- **Watch-direct BLE GATT lab sensors**: Tap **BLE Sensor** inside any step on Wear OS to scan and connect directly over
  Bluetooth LE to standard Bluetooth SIG instruments (Weight Scale, Health Thermometer, Environmental Sensing) or generic
  serial UART BLE adapters (Nordic UART, HM-10, Transparent UART) while your phone is outside the lab. View live readings
  in a compact banner at the top of the step, tap **Log Reading** for a timestamped snapshot, or record a continuous
  sensor stream; every logged reading queues offline in the watch outbox and syncs to your Android phone on reconnect.

![](shot:steps-android/bench-18-wear-ble-sensor)

- **Quick notes, variations, and read-only info**: Tap **Quick Note** to log preset bench phrases or dictate/type a note
  (with a confirmation prompt when **Mark as Variation** is checked), or tap **Notes & Info** to review recent step
  notes and cached session metadata. All offline mutations are stored in an append-only watch outbox and replayed
  idempotently to your phone and onward to your Cupcake server on reconnect.
- **Wear OS Ongoing Activity, Tile & Watch Face Complication**: While a preset step timer is running, Cupcake publishes
  a live **Ongoing Activity** status indicator on your Wear OS watch face and app launcher showing the active step number
  and countdown (tapping it jumps straight back to that session's step, and pausing, resetting, or completing the timer
  clears it automatically). You can also add the **Bench Step & Timer** Tile to your Wear OS carousel to view the active
  step, start or pause its preset timer directly from the Tile, or tap to jump straight into the step, and add the
  **Cupcake Bench Timer** complication (short text, long text, or ranged progress gauge) to any compatible watch face
  for a live preset countdown without opening the app.

## Hardware triggers and HID hotkeys

In noisy fume hoods or shared spaces, you can control Bench Mode with external hardware triggers:

- **Bluetooth headset or earbud button**: Pressing play/pause on a connected headset starts or stops command listening
  through `MediaSession` so you can talk through a lapel or bone-conduction mic.
- **USB or Bluetooth HID hotkeys**: Pair any keyboard, compact portable keypad, programmable macro pad, or foot pedal
  emitting standard Android keycodes:

| Hotkey | Action |
|---|---|
| `DPAD Left` / `DPAD Right` | Previous / Next step |
| `Space` or `Enter` | Start / Stop voice command listening |
| `T` | Start / Pause current step timer |
| `C` | Confirm pending mutation |
| `Escape` | Cancel pending mutation |

## Setting up offline wake word, on-device SLM, and dictation terms

Open **More > Transcription**:

1. Under **Bench Mode Wake Word**, tap **Download** beside **Offline Wake-Word Model** to fetch the on-device
   `sherpa-onnx` GigaSpeech keyword-spotting model (~5 MB extracted on device, zero external requests once downloaded).
2. Turn on **Enable Wake Word in Bench Mode**. Listening runs only while Bench Mode is open, releases the microphone
   cleanly while speech recognition or TTS is active, and resumes after a short cooldown.
3. Edit **Wake phrase** and tap **Save** to change **Hey Cupcake** to any English phrase (or comma-separated phrases)
   without retraining the model, and choose your default **Sensitivity** preset (**Quiet Room**, **Normal Lab**, or
   **Noisy Fume Hood**).
4. Under **Bench Mode On-Device SLM (Experimental)**, optionally tap **Download** to install the on-device **Qwen 2.5
   1.5B Instruct (Q8, ~1.6 GB)** MediaPipe model (or tap **Import Local MediaPipe Model (.task / .bin)** to sideload a
   model file), then turn on **Enable Free-Form Multi-Entity Narration**. You can delete the downloaded model at any
   time to free storage while keeping the built-in multi-clause parser active.
5. Add domain jargon under **My Dictation Terms**. Cupcake LIMS combines those terms with the session's project and
   protocol terms, the active protocol's step text and reagents, and cached Favourite display names to improve
   on-device recognition (see [Dictation and Translation]({filename}dictation.md)).

![](shot:steps-android/bench-05-settings)
