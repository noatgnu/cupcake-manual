Title: Hands-Free Bench Mode
Order: 08
Summary: Running protocols hands-free on macOS in a resizable floating Bench Mode window with voice commands, instrument display OCR and WebVTT streams, offline wake word, HID keypads, and customizable audio feedback.

**Bench Mode** on macOS opens your active protocol session in its own resizable two-pane window that can float above
instrument acquisition software, spreadsheets, or browsers. Everything runs on-device without a network connection: step
navigation, countdown timers, notes, variations, reagent deductions, and SDRF metadata edits write locally and sync
automatically when you reconnect.

## Opening the Bench Mode window

1. Open an active session (see [Sessions]({filename}sessions.md)) and click **Bench Mode** in the toolbar. A dedicated
   two-pane window opens with the active step, reagents, and embedded timer on the left, and live status, hotkeys,
   recent notes, and the command log on the right.
2. Click the pin icon (**Float on Top**) in the window toolbar to keep Bench Mode visible above other desktop apps while
   you work at an instrument or hood.

    ![](shot:steps-macos/bench-01-open)

## Voice, hotkey, and typed commands

Cupcake parses spoken and typed commands locally using a deterministic grammar and fuzzy matching against your active
protocol's reagents, cached Favourites, and offline ontologies.

| Category | Example Commands | Offline Action |
|---|---|---|
| Navigation | *"Next step"*, *"Previous step"*, *"Go to step 4"*, *"Read step"*, *"Read reagents"* | Moves the active step or reads it aloud |
| Timers | *"Start timer"*, *"Pause timer"*, *"Reset timer"*, *"Start 5 minute timer"* | Updates the step timer and schedules local alerts |
| Notes & Audio | *"Note: pellets lysed cleanly on ice"*, *"Record audio"* | Appends a local step annotation or opens audio capture |
| Instrument OCR | *"Read balance"*, *"Read pH"*, *"Read temperature"*, *"Read display"*, *"Start OCR stream"*, *"Record pH"* | Opens on-device display OCR (static snapshot or continuous WebVTT stream) with matching ROI preset |
| Variations | *"Variation: incubated 25 minutes instead of 20"* | Proposes a step variation for confirmation |
| Inventory | *"Used 20 micrograms of Trypsin Gold"* | Matches a stored reagent and proposes a stock deduction |
| SDRF Metadata | *"Set instrument to Orbitrap Velos"* | Resolves via cached Favourites or offline ontology terms |
| Calculators | *"Molarity 50 millimolar Tris in 100 milliliters"* | Computes mass and reads the result back |
| Control | *"Confirm"*, *"Cancel"*, *"Undo last"* | Approves, cancels, or undoes the latest bench action |

1. Running a note or timer command updates the step timer and recent notes immediately while logging every utterance
   and outcome in the right-hand **Voice & Command Log**.

    ![](shot:steps-macos/bench-02-command-timer)

2. State-changing commands such as variations, reagent deductions, and metadata edits show a **Confirm / Cancel** banner
   before saving. Press `C`, say *"Confirm"*, or click **Confirm** to commit, or press `Escape` to cancel.

    ![](shot:steps-macos/bench-03-confirmation)

## Instrument Display OCR and Continuous WebVTT Streams

Click the viewfinder button (**Instrument OCR**) in the Bench Mode toolbar, or issue a command such as *"Read balance"*,
*"Read pH"*, or *"Record pH"*, to read digital lab displays offline with on-device Apple Vision in a two-column desktop
sheet.

### Static Display Capture

1. Select **Static Display** and choose an instrument preset (**Single Display**, **Balance**, **pH + Temp**,
   **Incubator**, or **OD / NanoDrop**). Drag or resize up to three color-coded Region of Interest (ROI) boxes on the
   left canvas to frame each numeric readout.
2. Use a connected USB UVC webcam, Continuity Camera (iPhone mounted near the instrument), or built-in FaceTime camera,
   or switch to **Photo / Video** to import an existing image file.
3. Click **Read Display**. Cupcake runs on-device preprocessing for backlit LCDs, dark LED panels, and 7-segment
   displays, flags blurry frames, repairs common OCR confusions, parses numeric values and SI units, and speaks the
   reading aloud.
4. Review the parsed values in the right-hand inspector and click **Save Note + Proof Image** to save both a structured
   step note and the cropped proof image to the current step.

![](shot:steps-macos/bench-06-ocr-static)

### Continuous Stream to WebVTT

For titrations, temperature ramps, or overnight equilibration runs, switch to **Stream -> WebVTT** to attach a video
annotation whose WebVTT subtitle track records timestamped instrument readings:

- **Recording Mode & Interval**: Pick **Standard Video** (1s to 10s sampling) for real-time playback or **Time-Lapse**
  (10s to 60s sampling) for long runs with compact file sizes.
- **Cue Emission & Flicker Filtering**: Choose **On Change Only** (extending each cue while the value stays steady) or
  **Every Interval**. A temporal consensus filter suppresses single-frame LCD/LED flicker before emitting cues.
- **External Cameras & Feed Quality**: Pick any connected USB UVC camera, Continuity Camera, or built-in camera, and
  manually select **Standard (720p)**, **High (1080p)**, or **Maximum** feed quality. Both menus lock while streaming.
- **Imported Video Analysis**: Switch to **Photo / Video** and click **Analyze Video -> WebVTT** to generate synchronized
  OCR cues from an existing `.mp4` or `.mov` clip.
- **Caption Editing & CSV Export**: Saved streams become standard `video` step annotations with WebVTT captions that sync
  automatically. Open the annotation in the session timeline to edit cues in the Caption Editor or click **Export OCR
  CSV** to export a `start_s,end_s,<ROI labels...>` table, with one column per Region of Interest (for example `pH`,
  `Temp`).

![](shot:steps-macos/bench-07-ocr-stream)

## Continuous 2D Scan Stand and Bench Action QR Cards

Click **Scan Stand** in the Bench Mode command bar (or choose **Continuous Scan Stand** from the top-right window menu)
to scan continuously from any built-in FaceTime, external USB UVC, or Continuity camera with a 2.5-second per-payload
cooldown:

- **Reagent bottles and cryovials**: Scanning a cached stored reagent's 1D/2D barcode, web Share URL, or
  `cupcake://reagent/<id>` label announces the reagent aloud, suggests the remaining quantity if it matches the active
  step's reagents, and shows an inline **Confirm / Cancel** banner to log a session- and step-linked `ReagentAction`
  offline.
- **Unmatched barcodes**: Offers one-click **Register New** (pre-filling the barcode) or **Bind to Existing** to attach
  the barcode to an existing stored reagent.
- **Bench Action QR cards**: Hold printed QR command cards in front of the camera for zero-battery, noise-immune
  control: `cupcake://action/next-step`, `prev-step`, `timer-toggle`, `take-photo`, `start-note`, `read-display`,
  `confirm`, and `cancel`.

![](shot:steps-macos/bench-08-scan-stand)

### Printing the Bench Action QR Deck

Choose **Print / Export Bench QR Deck** from the Bench Mode toolbar menu (or **Settings > Transcription**) to generate
a formatted US Letter PDF sheet containing all 8 labeled Bench Action QR cards, ready to share or print.

![](shot:steps-macos/bench-09-qr-deck)

## Customizing feedback and wake word from the window toolbar

Click the speaker menu in the top-right corner of the Bench Mode window to tune audio feedback and wake-word behavior on
the fly:

- **Audio Feedback**: Switch between **Full Readback** (spoken confirmations plus alerts), **Earcons Only** (short audio
  chimes without speech), and **Quiet** (visual status only).
- **Wake Word**: Toggle hands-free wake-word listening once the offline model is downloaded.
- **Wake Sensitivity**: Select **Quiet Room**, **Normal Lab**, or **Noisy Fume Hood** to match your room acoustics.

![](shot:steps-macos/bench-04-controls-menu)

## Hardware triggers and HID hotkey customization

Every bench action is mapped to a single keystroke so you can control the window with your Mac keyboard, a compact USB
or Bluetooth keypad, a programmable macro pad, or a USB foot pedal:

| Hotkey | Action |
|---|---|
| `Left Arrow` / `Right Arrow` | Previous / Next step |
| `Space` or `Return` | Start / Stop voice command listening |
| `T` | Start / Pause current step timer |
| `C` | Confirm pending mutation |
| `Escape` | Cancel pending mutation |

You can also use a Bluetooth headset play/pause button to trigger voice command listening hands-free while moving around
the bench.

## Setting up offline wake word and custom vocabulary

Open **Settings > Transcription** (`Cmd+,`) and scroll to **Bench Mode Wake Word**:

1. Click **Download** beside **Offline Wake-Word Model** to fetch the on-device `sherpa-onnx` GigaSpeech keyword-spotting
   model (~5 MB extracted on disk, completely offline).
2. Turn on **Enable Wake Word in Bench Mode**. Listening runs only while a Bench Mode window is open, automatically
   pauses during dictation or spoken readback, and resumes after a short cooldown.
3. Edit **Wake Phrase** to customize the trigger from **Hey Cupcake** to any English phrase (or comma-separated phrases)
   with no model retraining, and choose a default **Sensitivity** preset.
4. Add protocol jargon, buffer names, or instrument models under **Custom Vocabulary** to boost on-device recognition
   alongside your active protocol's reagents and cached Favourite display names.

![](shot:steps-macos/bench-05-settings)
