Title: Hands-Free Bench Mode
Order: 08
Summary: Running protocols hands-free with on-device voice commands, offline wake word, Bluetooth headsets, HID keypads, and customizable audio feedback.

**Bench Mode** turns an active protocol session into a high-contrast, single-step workspace designed for gloved or
hands-busy work at the bench. Everything runs on-device without a network connection: step navigation, countdown timers,
step notes, variations, reagent deductions, and SDRF metadata edits write locally and sync automatically when you
reconnect.

## Opening Bench Mode

1. Open an active session (see [Sessions]({filename}sessions.md)) and tap the **Bench Mode** microphone button in the
   top toolbar. Your iPhone or iPad screen stays awake automatically while Bench Mode is open.

    ![](shot:steps-ios/bench-01-open)

2. Use **Tap to Speak Command** at the bottom, type a command directly, tap the camera button to attach a step photo, or
   step forward and back with the top navigation buttons.

## Voice and deterministic commands

Cupcake parses spoken and typed commands locally using a deterministic grammar and fuzzy matching against your active
protocol's reagents, cached Favourites, and offline ontologies.

| Category | Example Commands | Offline Action |
|---|---|---|
| Navigation | *"Next step"*, *"Previous step"*, *"Go to step 4"*, *"Read step"*, *"Read reagents"* | Moves the active step or reads it aloud |
| Timers | *"Start timer"*, *"Pause timer"*, *"Reset timer"*, *"Start 5 minute timer"* | Updates the step timer and schedules local alerts |
| Notes & Media | *"Note: pellets lysed cleanly on ice"*, *"Take photo"*, *"Record audio"* | Appends a local step annotation or opens capture |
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
