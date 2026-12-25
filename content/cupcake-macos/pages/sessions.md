Title: Sessions
Order: 03
Summary: Carrying out protocols step by step, with notes, photos and timers.

A session is one run of one or more protocols. Everyone in the session sees the same steps, notes and timers. The
**Sessions** tab lists them in the sidebar, searchable by name.

![](shot:gui-macos/sessions-list)

## Example session

The **Rab10 Overnight Culture** example uses **Expression and purification of Rab10 (1-181)**. Open the **Overnight culture** section to see the steps and add an annotation to the step it belongs to.

Click **Notebook View** in the toolbar (or press `⌘⇧B`) to read the session as one page. Section headings group the numbered steps. Step annotations appear under **Annotations**. **Add to Step** opens the picker with the destination shown above the tools.

![](shot:steps-macos/rab10-notebook)

![](shot:steps-macos/rab10-notebook-add)

## Starting a session

1. Click `+` in the toolbar (or choose **File > New Session...**) to open **New Session**, where you can name the run,
   choose whether it is public, and attach one or more protocols. A session can also be started directly from a
   protocol's detail toolbar.

    ![](shot:steps-macos/session-01-create)

    ![](shot:steps-macos/session-02-filled)

2. **Create** saves the session in the sidebar. Selecting it opens its attached sections and steps in the detail pane.

    ![](shot:steps-macos/session-03-detail)

Choose **Projects** when creating a session, or update its memberships in **Edit Session**. Metadata saved on a
session annotation can appear as a suggestion in the metadata editor of a job in the same project. See
[Using metadata from a project session]({filename}jobs.md#using-metadata-from-a-project-session).

## Running timers and adding annotations

1. Any step with a duration displays a countdown timer. Click **Start** to run the timer, and **Stop** or **Reset** to
   control it as you work through the step (see [Timers]({filename}timers.md) for the full timer walkthrough).

    ![](shot:steps-macos/session-04-timer-running)

2. Click **Add Annotation...** under a step to open **Add Annotation**: **Text**, **Photo**, **Video**, **Sketch**,
   **Calculator**, **Molarity Calculator**, **Audio**, and **Booking**.

    ![](shot:steps-macos/session-05-annotation-picker)

3. Choosing **Text** opens **Add Note** to record observations for that step.

    ![](shot:steps-macos/session-06-note-filled)

    **Save** attaches the note directly beneath the step, where its menu lets you edit, scratch, or move it into a
    folder.

    ![](shot:steps-macos/session-07-annotation-added)

## Session menu and keyboard shortcuts

The **Session** menu in the menu bar repeats the session view controls with keyboard shortcuts. Items that do not apply
to the current view are dimmed.

| Shortcut | Action |
|---|---|
| `⌘1` | Show Protocol |
| `⌘2` | Show Notes |
| `⌘⇧B` | Notebook View on or off |
| `⌘⇧H` | Hide Scratched on or off |
| `⌘⇧M` | Bench Mode |

## Session notes

Some notes belong to the whole session rather than one step, such as a photo of the bench setup or a spoken summary at
the end of the run.

1. Choose **Notes** in the toolbar, or press `⌘2`.
2. Click **Add Annotation...** under **Session Notes** and choose **Photo**, **Video**, **Sketch** or **Audio**.
3. An audio note or recorded video is saved as soon as you click **Save**. When an on-device engine is selected
   in **Settings > Transcription**, it then joins the on-device transcription queue, so you can keep working while it
   is transcribed.

    ![](shot:steps-macos/session-annotations-01-queued)

4. The transcript appears under the note when the device finishes, and the note syncs to the server like any other.

    ![](shot:steps-macos/session-annotations-02-transcribed)

Session notes have the same menu as step annotations, so you can scratch or delete them, and **Browse Folders** sorts
them into folders.

## Sharing and exporting

The detail toolbar provides **Manage Access**, which grants specific people editor or viewer access the same way it
does for protocols (see [Protocols]({filename}protocols.md)), and **Export to protocols.io**, which copies the
session's steps and annotations to your protocols.io account as a new protocol version.

## Hands-free Bench Mode

For gloved or hands-busy bench work, click **Bench Mode** in the session toolbar to open a resizable, floating two-pane
window with voice commands, offline wake word, and keyboard or keypad hotkeys. See
[Hands-Free Bench Mode]({filename}bench-mode.md) for the full command reference and customization options.
