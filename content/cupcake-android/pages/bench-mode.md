Title: Hands-Free Bench Mode
Order: 10
Summary: Running protocols hands-free on Android with on-device voice commands, offline wake word, Bluetooth headsets, HID keypads, and customizable audio feedback.

**Bench Mode** turns an active protocol session into a high-contrast, single-step workspace built for gloved or
hands-busy work at the bench. Everything runs on-device without a network connection: step navigation, countdown timers,
step notes, variations, reagent deductions, and SDRF metadata edits write locally to Room and sync automatically through
the outbox when you reconnect.

## Opening Bench Mode

1. Open an active session (see [Sessions]({filename}sessions.md)) and tap the **Bench Mode** microphone button in the
   top app bar. Your device screen stays awake automatically while Bench Mode is open.

    ![](shot:steps-android/bench-01-open)

2. Tap **Tap to Speak Command** at the bottom, type a command directly, tap the camera button to capture a step photo,
   or move between steps with the arrow buttons at the top.

## Voice and deterministic commands

Cupcake LIMS parses spoken and typed commands locally using a deterministic grammar and fuzzy matching against your
active protocol's reagents, cached Favourites, and offline ontologies.

| Category | Example Commands | Offline Action |
|---|---|---|
| Navigation | *"Next step"*, *"Previous step"*, *"Go to step 4"*, *"Read step"*, *"Read reagents"* | Moves the active step or reads it aloud |
| Timers | *"Start timer"*, *"Pause timer"*, *"Reset timer"*, *"Start 5 minute timer"* | Updates the step timer and schedules local alerts |
| Notes & Photos | *"Note: pellets lysed cleanly on ice"*, *"Take photo"* | Appends a local step note or launches camera capture |
| Variations | *"Variation: incubated 25 minutes instead of 20"* | Proposes a step variation for confirmation |
| Inventory | *"Used 20 micrograms of Trypsin Gold"* | Matches a stored reagent and proposes a stock deduction |
| SDRF Metadata | *"Set instrument to Orbitrap Velos"* | Resolves via cached Favourites or offline ontology terms |
| Calculators | *"Molarity 50 millimolar Tris in 100 milliliters"* | Computes mass and reads the result back |
| Control | *"Confirm"*, *"Cancel"*, *"Undo last"* | Approves, cancels, or undoes the latest bench action |

1. Running a note or timer command updates the active step immediately and records every utterance and outcome under
   **Voice & Command Log**.

    ![](shot:steps-android/bench-02-command-timer)

2. State-changing commands such as variations, reagent deductions, and metadata edits pause with a **Confirm / Cancel**
   card so nothing alters your notebook unexpectedly. Say *"Confirm"*, press the confirm hotkey, or tap **Confirm** to
   commit.

    ![](shot:steps-android/bench-03-confirmation)

## Customizing feedback and noise handling in Bench Mode

Tap the speaker icon in the top-right corner of Bench Mode to adjust audio feedback and wake-word sensitivity while
staying on your current step:

- **Audio Feedback**: Choose **Full Readback** (spoken confirmations plus chimes), **Earcons Only** (short tones without
  speech, useful in shared labs), or **Quiet** (visual feedback only).
- **Wake Word**: Toggle hands-free wake-word listening on or off once the offline model is downloaded.
- **Wake Sensitivity**: Switch between **Quiet Room**, **Normal Lab**, and **Noisy Fume Hood** to adapt to background
  equipment noise.

![](shot:steps-android/bench-04-controls-menu)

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

## Setting up offline wake word and custom vocabulary

Open **More > Transcription** and scroll to **Bench Mode Wake Word**:

1. Tap **Download** beside **Offline Wake-Word Model** to fetch the on-device `sherpa-onnx` GigaSpeech keyword-spotting
   model (~5 MB extracted on device, zero external requests once downloaded).
2. Turn on **Enable Wake Word in Bench Mode**. Listening runs only while Bench Mode is open, releases the microphone
   cleanly while speech recognition or TTS is active, and resumes after a short cooldown.
3. Edit **Wake phrase** and tap **Save** to change **Hey Cupcake** to any English phrase (or comma-separated phrases)
   without retraining the model, and choose your default **Sensitivity** preset (**Quiet Room**, **Normal Lab**, or
   **Noisy Fume Hood**).
4. Add domain jargon under **Custom Vocabulary**. Cupcake LIMS combines those terms with the active protocol's step
   text, reagents, and cached Favourite display names to improve on-device recognition.

![](shot:steps-android/bench-05-settings)
