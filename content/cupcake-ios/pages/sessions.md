Title: Sessions
Order: 03
Summary: Carrying out protocols step by step, with notes, photos and timers.

A session is one run of one or more protocols. Everyone in the session sees the same steps, notes and timers. The
**Sessions** tab lists them, searchable by name.

![](shot:gui-ios/sessions-list)

## Example session

The **Rab10 Overnight Culture** example uses **Expression and purification of Rab10 (1-181)**. Open the **Overnight culture** section to see the steps and add an annotation to the step it belongs to.

Turn on **Notebook View** in **View Options** to read the session as one page. Section headings group the numbered steps. Step annotations appear under **Annotations**. **Add to Step** opens the picker with the destination shown above the tools.

![](shot:steps-ios/rab10-notebook)

![](shot:steps-ios/rab10-notebook-add)

On iPad, the session list and Notebook View can be visible at the same time.

![](shot:gui-ipados/rab10-notebook)

![](shot:gui-ipados/rab10-notebook-add)

## Session toolbar and View Options

The session toolbar keeps three controls: **Bench Mode**, **View Options** (the slider icon), and, for synced
sessions, the **Session Actions** menu (`...`).

**View Options** slides up from the bottom of the screen on iPhone and opens as a popover on iPad. Each change applies
straight away. Swipe down or tap outside the panel to close it. It holds:

- **Protocol** / **Notes**: switch between the steps of the attached protocols and the session-level notes.
- **Protocol**: choose which protocol to show, when the session has more than one.
- **Notebook View**: show the whole session as one page.
- **Hide Scratched**: hide annotations that have been crossed out.
- **Pin to Apple Watch**: keep this session cached on your watch (see
  [Hands-Free Bench Mode]({filename}bench-mode.md#caching-sessions-on-apple-watch)).

**Session Actions** holds **Refresh**, **Edit Session**, **Export to protocols.io…**, **Manage Access**, and
**Delete Session**. On iPad it also holds **Open in New Window**.

### Keyboard shortcuts on iPad

With a keyboard attached, hold `⌘` to see the **Session** menu.

| Shortcut | Action |
|---|---|
| `⌘1` | Show Protocol |
| `⌘2` | Show Notes |
| `⌘⇧B` | Notebook View on or off |
| `⌘⇧H` | Hide Scratched on or off |
| `⌘⇧M` | Bench Mode |
| `⌘⌥V` | View Options |

## Starting a session

1. Tap the add button (`+`) in the toolbar to open **New Session**, where you can name the run, choose whether it is
   public, and attach one or more protocols. A session can also be started directly from a protocol's detail screen.

    ![](shot:steps-ios/session-01-create)

    ![](shot:steps-ios/session-02-filled)

2. **Create** saves the session and opens it directly, showing its attached sections and steps.

    ![](shot:steps-ios/session-03-detail)

Choose **Projects** when creating a session, or update its memberships in **Edit Session**. Metadata saved on a
session annotation can appear as a suggestion in the metadata editor of a job in the same project. See
[Using metadata from a project session]({filename}jobs.md#using-metadata-from-a-project-session).

## Running timers and adding annotations

1. Any step with a duration displays a countdown timer. Tap **Start** to run the timer, and **Stop** or **Reset** to
   control it as you work through the step (see [Timers]({filename}timers.md) for the full timer walkthrough).

    ![](shot:steps-ios/session-04-timer-running)

2. Tap **Add Annotation...** under a step to open **Add Annotation**: **Text**, **Photo**, **Video**, **Sketch**,
   **Calculator**, **Molarity Calculator**, **Audio**, and **Booking**.

    ![](shot:steps-ios/session-05-annotation-picker)

3. Choosing **Text** opens **Add Note** to record observations for that step.

    ![](shot:steps-ios/session-06-note-filled)

    **Save** attaches the note directly beneath the step, where its menu lets you edit, scratch, or move it into a
    folder.

    ![](shot:steps-ios/session-07-annotation-added)

## Session notes

Some notes belong to the whole session rather than one step, such as a photo of the bench setup or a spoken summary at
the end of the run.

1. Open **View Options** and choose **Notes**, or press `⌘2` on iPad with a keyboard.
2. Tap **Add Annotation...** under **Session Notes** and choose **Photo**, **Video**, **Sketch** or **Audio**.
3. An audio note or recorded video is saved as soon as you tap **Save**. When an on-device engine is selected
   in **Settings > Transcription**, it then joins the on-device transcription queue, so you can keep working while it
   is transcribed.

    ![](shot:steps-ios/session-annotations-01-queued)

4. The transcript appears under the note when the device finishes, and the note syncs to the server like any other.

    ![](shot:steps-ios/session-annotations-02-transcribed)

Session notes have the same menu as step annotations, so you can scratch or delete them, and **Browse Folders** sorts
them into folders.

## Sharing and exporting

The **Session Actions** menu (`...`) provides **Manage Access**, which grants specific people editor or viewer access the
same way it does for protocols (see [Protocols]({filename}protocols.md)), and **Export to protocols.io**, which copies
the session's steps and annotations to your protocols.io account as a new protocol version.

## Hands-free Bench Mode

For gloved or hands-busy bench work, tap the **Bench Mode** microphone button in the session toolbar to switch to a
single-step voice, wake-word, and hotkey workspace. See [Hands-Free Bench Mode]({filename}bench-mode.md) for the full
command reference, hardware triggers, and wake-word customization.
