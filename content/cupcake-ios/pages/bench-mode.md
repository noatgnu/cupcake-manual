Title: Hands-Free Bench Mode
Order: 08
Summary: Running protocols hands-free with on-device voice commands, instrument display OCR and continuous WebVTT streams, offline wake word, Bluetooth headsets, HID keypads, and customizable audio feedback.

**Bench Mode** turns an active protocol session into a high-contrast, single-step workspace designed for gloved or
hands-busy work at the bench. Everything runs on-device without a network connection: step navigation, countdown timers,
step notes, variations, reagent deductions, and SDRF metadata edits write locally and sync automatically when you
reconnect.

## Opening Bench Mode

1. Open an active session (see [Sessions]({filename}sessions.md)) and tap the **Bench Mode** microphone button in the
   top toolbar. Your iPhone or iPad screen stays awake automatically while Bench Mode is open.

    ![](shot:steps-ios/bench-01-open)

2. Tap the microphone button at the bottom to speak a command, type a command directly, open Instrument OCR or **Bench
   Scan Stand**, tap the camera button to attach a step photo, or step forward and back with the top navigation buttons.

## Voice and deterministic commands

Cupcake parses spoken and typed commands locally using a deterministic grammar and fuzzy matching against your active
protocol's reagents, cached Favourites, and offline ontologies.

| Category | Example Commands | Offline Action |
|---|---|---|
| Navigation | *"Next step"*, *"Previous step"*, *"Go to step 4"*, *"Read step"*, *"Read reagents"* | Moves the active step or reads it aloud |
| Timers | *"Start timer"*, *"Pause timer"*, *"Reset timer"*, *"Start 5 minute timer"* | Updates the step timer and schedules local alerts |
| Notes & Media | *"Note: pellets lysed cleanly on ice"*, *"Take photo"*, *"Record audio"* | Appends a local step annotation or opens capture |
| Instrument OCR | *"Read balance"*, *"Read pH"*, *"Read temperature"*, *"Read display"*, *"Start OCR stream"*, *"Record pH"* | Opens on-device display OCR (static snapshot or continuous WebVTT stream) with matching ROI preset |
| Variations | *"Variation: incubated 25 minutes instead of 20"* | Proposes a step variation for confirmation |
| Inventory | *"Used 20 micrograms of Trypsin Gold"* | Matches a stored reagent and proposes a stock deduction |
| SDRF Metadata | *"Set instrument to Orbitrap Velos"* | Resolves via cached Favourites or offline ontology terms |
| Calculators | *"Molarity 50 millimolar Tris in 100 milliliters"* | Computes mass and reads the result back |
| Control | *"Confirm"*, *"Cancel"*, *"Undo last"* | Approves, cancels, or undoes the latest bench action |

1. Running a note or timer command updates the active step immediately and records every utterance and action under
   **Voice & Command Log**.

    ![](shot:steps-ios/bench-02-command-timer)

2. State-changing commands such as variations, reagent deductions, and metadata edits pause with a **Confirm / Cancel**
   banner so nothing alters your lab record unintentionally. Speak *"Confirm"*, press the confirm hotkey, or tap
   **Confirm** to commit.

    ![](shot:steps-ios/bench-03-confirmation)

## Instrument Display OCR and Continuous WebVTT Streams

Tap the viewfinder icon (**Instrument OCR**) in Bench Mode, or say a command such as *"Read balance"*, *"Read pH"*, or
*"Record pH"*, to read digital lab displays completely offline with on-device Apple Vision.

### Static Display Capture

1. Choose **Static Display** and pick an instrument preset (**Single Display**, **Balance**, **pH + Temp**,
   **Incubator**, or **OD / NanoDrop**). Drag or resize up to three color-coded Region of Interest (ROI) boxes over the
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
  matched, and opens a **Confirm / Cancel** banner for a session- and step-linked deduction.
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

![](shot:steps-ios/bench-04-controls-menu)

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
  Note*, and *Deduct Cupcake Reagent*) that you can bind to the Action Button or invoke via Siri while offline.

## Setting up offline wake word and custom vocabulary

Open **Settings > Transcription** and scroll to **Bench Mode Wake Word**:

1. Tap **Download** beside **Offline Wake-Word Model** to fetch the on-device `sherpa-onnx` GigaSpeech keyword-spotting
   model (~5 MB extracted on device, no cloud calls).
2. Turn on **Enable Wake Word in Bench Mode**. Wake-word listening stays scoped to Bench Mode, automatically pauses
   while you dictate or while TTS is speaking, and resumes after a short cooldown.
3. Edit **Wake Phrase** to change the trigger from **Hey Cupcake** to any English phrase (or comma-separated phrases)
   without retraining the model, and pick your default **Sensitivity** preset.
4. Add lab jargon, protein names, or reagent abbreviations under **Custom Vocabulary**. Cupcake combines those terms
   with the active protocol's step text, reagents, and cached Favourite display names to prime on-device recognition.

![](shot:steps-ios/bench-05-settings)
