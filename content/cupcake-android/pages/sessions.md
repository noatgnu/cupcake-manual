Title: Sessions
Order: 03
Summary: Carrying out protocols step by step, with notes, photos and timers.

A session is one run of one or more protocols. Everyone in the session sees the same steps, notes and timers. The
**Sessions** tab lists them, searchable by name.

![](shot:gui-android/sessions-list)

## Example session

The **Rab10 Overnight Culture** example uses **Expression and purification of Rab10 (1-181)**. Open the **Overnight culture** section to see the steps and add an annotation to the step it belongs to.

![](shot:steps-android/rab10-session)

## Starting a session

1. The add button (`+`) opens **New Session**, where you can name the run, choose whether it is public, and attach one
   or more protocols.

    ![](shot:steps-android/session-01-create)

    ![](shot:steps-android/session-02-filled)

2. **Create** saves the session as a draft. Opening it from the **Sessions** tab displays its attached protocols,
   sections, and steps.

    ![](shot:steps-android/session-03-detail)

Choose **Projects** when creating a session, or update its memberships in **Edit Session**. Metadata saved on a
session annotation can appear as a suggestion in the metadata editor of a job in the same project. See
[Using metadata from a project session]({filename}jobs.md#using-metadata-from-a-project-session).

## Running timers and adding annotations

1. Any step with a duration shows a countdown timer. Tap **Start Timer** to start it, and **Stop** or **Reset** to
   control it as you work through the step (see [Timers]({filename}timers.md) for the full timer walkthrough).

    ![](shot:steps-android/session-04-timer-running)

2. Tap **Add annotation** under a step to open the annotation picker: **Text note**, **Photo**, **Video**, **Record
   video**, **Audio note**, **Sketch**, **Calculator**, and more.

    ![](shot:steps-android/session-05-annotation-picker)

3. Choosing **Text note** opens **Add Note** to record observations for that step.

    ![](shot:steps-android/session-06-note-filled)

    **Save** attaches the note directly beneath the step, where its menu (⋮) lets you edit, scratch, or move it into a
    folder.

    ![](shot:steps-android/session-07-annotation-added)

4. When a run differs from the protocol, tap **Add variation** under the step. Describe the change and enter how long
   the step actually took in the **d**, **h**, **m** and **s** boxes. Values roll over, so 90 minutes is saved as
   1h 30m. **Add variation** appears once the session and its protocol have synced, because variations are saved on
   the server.

    ![](shot:steps-android/session-variation-01-dialog)

    **Save** adds the variation under the step, where everyone in the session can see it.

    ![](shot:steps-android/session-variation-02-added)

## Session annotations

Some notes belong to the whole session rather than one step, such as a photo of the bench setup or a spoken summary at
the end of the run. The **Session annotations** section sits under the session status, above the protocols.

1. Tap **Add annotation** in that section and choose **Photo**, **Video**, **Record video**, **Audio note** or
   **Sketch**.
2. An audio note or recorded video is saved as soon as you tap **Save**. When an on-device engine is selected in
   **Settings > Transcription**, it then joins the on-device transcription queue, so you can keep working while it is
   transcribed.

    ![](shot:steps-android/session-annotations-01-queued)

3. The transcript appears under the note when the device finishes, and the note syncs to the server like any other.

    ![](shot:steps-android/session-annotations-02-transcribed)

Session annotations have the same menu (⋮) as step annotations, so you can scratch or delete them. Readings that Bench
Mode records for the session also appear in this list.

## Managing a session

The top bar keeps three controls: **Bench Mode**, **View options** (the sliders icon), and the overflow menu (⋮).

**View options** opens a sheet from the bottom of the screen with two switches, **Hide scratched** and **Pin to Wear OS
watch**. Each change applies straight away. Swipe down, tap outside the sheet, or press Back to close it.

The overflow menu holds **Folders**, **Edit session**, **Manage access**, **Export to protocols.io**, and
**Delete session**.

### Keyboard shortcuts

With a hardware keyboard attached, these shortcuts work on the session screen. Press `Meta` + `/` to see them in the
system shortcut list under **Session**.

| Shortcut | Action |
|---|---|
| `Ctrl+Shift+H` | Hide scratched on or off |
| `Ctrl+Shift+M` | Bench Mode |
| `Ctrl+Alt+V` | View options |

![](shot:steps-android/session-08-overflow)

## Hands-free Bench Mode

For gloved or hands-busy bench work, tap the **Bench Mode** microphone button in the session top bar to switch to a
single-step voice, wake-word, and hotkey workspace. See [Hands-Free Bench Mode]({filename}bench-mode.md) for the full
command reference, hardware triggers, and wake-word customization.
