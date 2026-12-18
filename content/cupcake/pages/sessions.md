Title: Sessions
Order: 04
Summary: Carrying out protocols step by step, with notes, recordings, bookings and timers.
Screens: protocols/sessions, protocols/sessions/:id

A session is one run of one or more protocols. Everyone in the session sees the same steps, notes and timers.

## Example session

The **Rab10 Overnight Culture** example uses **Expression and purification of Rab10 (1-181)**. Open the **Overnight culture** section to see the steps and add an annotation to the step it belongs to.

## Starting a session

1. On a protocol, choose **Start Session**, name the session and choose **Create & Start Session**. A public session
   can be viewed by everyone.

    ![](shot:steps-cupcake/protocol-07-new-session)

2. **Sessions** lists your sessions; **Open Session** opens one.

    ![](shot:steps-cupcake/protocol-08-sessions)

![](shot:gui-cupcake/cupcake-sessions)

Choose **Projects** when starting a session, or change its memberships later in **Edit Session**. Structured
metadata saved on a session annotation can then appear as a suggestion when someone with access edits a job
metadata column in the same project. See [Using metadata from a project session]({filename}jobs.md#using-metadata-from-a-project-session).

## Working through the steps

The session shows the protocol's sections and the current step, with its instructions and the reagents it needs.
**Previous Step** and **Next Step** move between steps, in a single view or as a list.

![](shot:steps-cupcake/protocol-09-session)

![](shot:gui-cupcake/cupcake-session)

## Annotations

**Add Annotation** (or **Add**, once the step has annotations) adds to the step, chosen at the top of the dialog:

- **Text**: a note.

    ![](shot:steps-cupcake/protocol-10-note)

- **Upload**: an image, video, audio recording or file, with a description.

    ![](shot:steps-cupcake/annotation-01-upload)

- **Record**: an audio, video or screen recording, made in the browser.
- **Sketch**: a drawing, with a mouse, a pen or a finger. Choose the colour and brush size, undo and redo, or erase.

    ![](shot:steps-cupcake/annotation-02-sketch)

- **Calc**: a calculator, standard or scientific. Its history is kept with the step.

    ![](shot:steps-cupcake/annotation-03-calculator)

- **Molarity**: works out a mass, a volume or a concentration from the other two and the molecular weight, or a
  dilution (C1V1 = C2V2). Search a reagent to fill in its molecular weight.

    ![](shot:steps-cupcake/annotation-04-molarity)

- **Book**: books an instrument for the step. The timeline shows its other bookings, and warns of an overlap; see
  [Instruments]({filename}instruments.md) for when a booking needs approval.

    ![](shot:steps-cupcake/annotation-05-booking)

Choose **Save**. The step lists its annotations; **Hide scratched** hides those crossed out.

![](shot:steps-cupcake/protocol-11-noted)

![](shot:steps-cupcake/annotation-06-annotations)

**Book** beside a reagent reserves a quantity of it from storage. A booking can be deleted until the site's deletion
window before it starts.

## Transcription {: apps="web" }

Audio and video recordings can be transcribed automatically, and the transcript is kept with the recording.

## Timers

A step with a duration has one timer, shared by everyone in the session: starting, pausing or resetting it does so
for everyone.

1. **Start Timer** (the green button beside the time) starts it.

    ![](shot:steps-cupcake/timer-01-step)

    ![](shot:steps-cupcake/timer-02-running)

2. **Pause Timer** pauses it; starting it again carries on from where it stopped.

    ![](shot:steps-cupcake/timer-03-paused)

3. **Reset Timer** puts it back to the step's duration.

    ![](shot:steps-cupcake/timer-04-reset)

Every timer, with its history, is also listed on [Timers]({filename}timers.md).

## Who can take part

On **Sessions**, select a session and choose **Edit Session** to set its name, whether it is public, its planned
dates, and its **editors** and **viewers**: editors can change the session, viewers can only view it.

1. Search for a user under **Editors and Viewers**.

    ![](shot:steps-cupcake/share-01-search)

2. Choose **Editor** or **Viewer**, then **Save Changes**.

    ![](shot:steps-cupcake/share-02-viewer)

## Live sessions {: apps="web" }

**Live Session** opens a video call with the others in the session.

## Exporting

**Export HTML** downloads the session with its protocols and annotations as a web page. **Export to protocols.io**
posts it as protocols.io runs; see [protocols.io]({filename}protocols-io.md).

![](shot:steps-cupcake/share-03-export)
