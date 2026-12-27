Title: Instrument jobs
Order: 04
Summary: Submitting samples to be run on an instrument, with their metadata table.

An instrument job asks the staff running an instrument to run your samples. Each job has a metadata table describing
its samples, following the SDRF format. The **Jobs** tab lists them, searchable by name, with a status filter.

![](shot:gui-ios/jobs-list)

## Creating a job

1. Tap the add button (`+`) in the toolbar to open **New Job**, name the job, and choose its type.

    ![](shot:steps-ios/job-01-create)

    ![](shot:steps-ios/job-02-filled)

2. The job opens as a draft. Until it is submitted, only you can change it.

    ![](shot:steps-ios/job-03-draft)

3. Enter the **Funder** and **Cost Center**, then tap **Save Details**.

    ![](shot:steps-ios/job-04-funding)

4. Under **Lab Group**, select the lab group that will process the job, then tap **Assign Staff** to choose who from
   the group will run it.

    ![](shot:steps-ios/job-05-labgroup-staff)

5. Under **Metadata Table**, tap **Create from Template** (or create a blank table), set **Sample Count**, and choose a
   template.

    ![](shot:steps-ios/job-06-create-table)

## Metadata editor

Once a metadata table is attached, the job screen shows a summary card with the table name, sample count, column count,
required empty cells, and staff-only column count instead of listing every column inline.

![](shot:steps-ios/metadata-editor-01-summary)

Tap **Open Editor** to open the dedicated metadata editor. On iPhone it pushes onto the navigation stack; on iPad it
opens full screen with an **Open in New Window** button in the toolbar when you want it side by side with another
screen.

### Views on iPhone and iPad

On iPhone, switch between three views at the top of the editor:

- **Groups** lists each column by its distinct values and the sample ranges that share them. Tapping a group edits all
  of its samples at once. Columns where every sample has a different value collapse into a single row such as **13
  different values** that expands on tap.

    ![](shot:steps-ios/metadata-editor-02-groups)

- **Sample** shows every column for one sample at a time, with previous and next buttons and horizontal swiping for
  checking samples at the instrument.

    ![](shot:steps-ios/metadata-editor-03-sample-card)

- **Map** shows one square per cell across the whole table, using both colour and an icon for each state (filled,
  required, invalid, N/A, locked, or waiting to sync). Zoom through colour, short-value, and full-cell steps, or tap
  any column to jump straight to its groups. VoiceOver reads a per-column summary for each row.

    ![](shot:steps-ios/metadata-editor-04-overview-map)

On iPad, the editor opens in a spreadsheet **Grid** with a frozen sample-name column and a pinned column header row,
and a toolbar switcher lets you toggle between **Grid** and **Grouped** layouts (remembered per device). See
[Using an iPad]({filename}ipad.md#working-in-several-windows).

### Column rules, validation, and Needs attention

The editor enforces the rules set on the table and its columns:

- Locked tables are read-only. Read-only, hidden, and staff-only columns stay locked unless you have permission to edit
  staff-only metadata on the job.
- Required cells are flagged when empty. Values are checked against column validators, allowed choices, units, and any
  imported offline ontology packs.
- Tapping **Attention** (or **Needs attention** on iPad) filters the view to columns with empty required cells, invalid
  values, or sync conflicts.
- Tapping a cell opens the value editor with ontology autocomplete, favourites, and project session suggestions.

### Spreadsheet tools and offline editing

The tools bar below the filter gives you bulk editing tools that work offline and keep a session **Undo** and **Redo**
history:

- **Copy TSV** and **Paste TSV** exchange tab-separated values with Excel or other spreadsheets. **Paste TSV** opens a
  preview of every cell change and flags invalid or locked cells before anything is applied.

    ![](shot:steps-ios/metadata-editor-05-paste-preview)

- **Find & Replace** previews every matching cell across the current column or the whole table before applying changes.

    ![](shot:steps-ios/metadata-editor-06-find-replace)

- In iPad **Grid** layout, you also have **Select Range**, **Fill Down** (copying from the top of a range, or from the
  row above on a single cell), **Fill Series** (numbering samples in sequence), **Clear**, and hardware keyboard
  navigation (arrow keys, `Tab`, `Return`, and `Delete`).

Edits apply locally straight away and merge into one queued bulk change per column while offline, marking only the
edited cells as waiting to sync. If someone else changed the same column on the server before your edit syncs, **Sync
Issues** offers **Keep Mine** to send your version anyway, or **Use Server** to take the server's version.

You can also manage **Sample Pools**, import SDRF files, or open the export menu in the toolbar to write the table out
as an **SDRF** file or an **Excel** spreadsheet.

![](shot:steps-ios/job-08-export-menu)

## Using metadata from a project session

Choose a **Project** when creating the job, or change it from the job details. In **Edit Session**, select the same
project under **Projects**. A session can belong to several projects.

![](shot:steps-ios/job-project-assignment)

Tap **Open Editor**, then open a column in the job's metadata table. Under **Project Session Annotations**, choose the
value from an annotation in the same project. For example, **Homo sapiens** fills the organism field. Check the value
and select **Save** to apply it to the job.

![](shot:steps-ios/job-project-suggestions)

![](shot:steps-ios/job-project-suggestion-saved)

## Job notes

The **Notes** section at the bottom of a job is shared between the person who requested the job and the core staff
assigned to it. Use it for handover details, such as where the samples are or which gradient to run. Each note shows
who wrote it and when, with a coloured dot for whether it came from the **Requester** (blue) or **Core Staff**
(orange). The key below the notes shows which colour is which, and VoiceOver reads the role aloud.

If you are both the requester and assigned staff, choose who you are posting as under **Post As**.

![](shot:steps-ios/job-notes-01-empty)

Tap **Add Note...** and choose **Text**, **Photo**, **Video**, **Sketch** or **Audio**.

![](shot:steps-ios/job-notes-02-add)

Audio and video notes are transcribed on the device, the same way as session notes (see **Dictation**). Notes work
offline. They are kept in the notebook and sent when the device reconnects, and they are included in notebook backups.
Swipe left on a note, or touch and hold it, to cross it out or delete it.

![](shot:steps-ios/job-notes-03-notes)

## Submitting or cancelling a job

Tap **Submit** to send the job for processing. Its status changes from **Draft** to **Submitted**, and its assigned
staff (or the lab group's members when none are assigned) take it from there. **Cancel Job** cancels an active job.

![](shot:steps-ios/job-09-submitted)
