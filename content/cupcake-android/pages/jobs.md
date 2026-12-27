Title: Instrument jobs
Order: 04
Summary: Submitting samples to be run on an instrument, with their metadata table.

An instrument job asks the staff running an instrument to run your samples. Each job has a metadata table describing
its samples, following the SDRF format. The **Jobs** tab lists them, searchable by name, with a status filter.

![](shot:gui-android/jobs-list)

## Creating a job

1. The add button names the job and assigns its type.

    ![](shot:steps-android/job-01-create)

    ![](shot:steps-android/job-02-filled)

2. The job opens as a draft. Until it's submitted, only you can change it.

    ![](shot:steps-android/job-03-draft)

3. Enter the funder and cost centre, then **Save Details**.

    ![](shot:steps-android/job-04-funding)

4. **Change** assigns a lab group to the job.

    ![](shot:steps-android/job-05-labgroup-picker)

    With a lab group assigned, **Staff** and **Metadata Table** appear.

    ![](shot:steps-android/job-06-labgroup-set)

5. **Assign Staff** chooses who from the lab group will run the job.

    ![](shot:steps-android/job-07-staff-picker)

    ![](shot:steps-android/job-08-staff-checked)

    ![](shot:steps-android/job-09-staff-set)

6. **Create Metadata Table** sets the sample count and either starts blank or fills in from an existing template.

    ![](shot:steps-android/job-10-create-table)

Once created, the job screen shows a metadata summary card with the table name, sample count, column count, required
empty cells, and staff-only column count.

![](shot:steps-android/metadata-editor-01-summary)

## Metadata editor

Tap **Open Editor** on the summary card to open the full-screen metadata editor.

### Views on phones and tablets

On phones, switch between three views at the top of the editor:

- **Groups** lists each column by its distinct values and the sample ranges that share them. Tapping a group edits all
  of its samples at once. Columns where every sample differs collapse into a single expandable row such as **13
  different values**.

    ![](shot:steps-android/metadata-editor-02-groups)

- **Sample** shows every column for one sample at a time, with previous and next buttons and horizontal swiping for
  checking samples at the instrument.

    ![](shot:steps-android/metadata-editor-03-sample-card)

- **Map** shows one square per cell across the table using both colour and an icon for each state (filled, required,
  invalid, N/A, locked, or waiting to sync). Zoom through colour, short-value, and full-cell steps, or tap any column
  to open its groups. TalkBack reads a per-column summary for each row.

    ![](shot:steps-android/metadata-editor-04-overview-map)

On tablets, the editor opens in a spreadsheet **Grid** with a frozen sample-name column and pinned column headers, with
a **Grid / Grouped** switcher in the toolbar (remembered per device). See [Using a tablet]({filename}tablet.md#jobs).

### Column rules, validation, and Needs attention

- Locked tables are read-only. Read-only, hidden, and staff-only columns stay locked unless you can edit staff-only
  metadata on the job.
- Required cells are flagged when empty. Values are checked against column validators, allowed choices, units, and any
  imported offline ontology packs.
- Tap **Attention** to filter down to columns with empty required cells, invalid values, or sync conflicts.
- Tapping a cell or group opens the value editor with ontology autocomplete, favourites, and project session
  suggestions.

### Spreadsheet tools and offline editing

Session **Undo** and **Redo** sit in the top bar on phones (and in the tools bar on tablets). On phones, the overflow
menu (`⋮`) opens **Find & Replace**, **Paste TSV**, **Copy TSV**, **Remove Samples**, **Share Table**, and export
options:

- **Paste TSV** previews every parsed cell change from Excel or another spreadsheet and flags invalid or locked cells
  before applying.

    ![](shot:steps-android/metadata-editor-05-paste-preview)

- **Find & Replace** previews every matching cell across the current column or whole table before replacing.

    ![](shot:steps-android/metadata-editor-06-find-replace)

- In tablet **Grid** layout, the tools bar adds **Select Range**, **Fill Down** (copying from the top of a range, or
  from the row above on a single cell), **Fill Series**, **Clear**, and hardware keyboard navigation (arrow keys,
  `Tab`, `Enter`, `Delete`, and `Ctrl` shortcuts).

Edits apply locally straight away and merge into one queued bulk change per column while offline, marking only the
edited cells as waiting to sync. If a column changed on the server before your edit syncs, **Sync Issues** offers
**Keep Mine** to send your version anyway, or **Use Server** to take the server's version.

Inside the metadata editor, **Add Metadata Field** and **Sample Pools** let you add columns and pool samples, and the
export options write the table out as an Excel spreadsheet or an SDRF file.

## Using metadata from a project session

Choose a **Project** when creating the job, or change it from the job details. In **Edit Session**, select the same
project under **Projects**. A session can belong to several projects.

![](shot:steps-android/job-project-assignment)

Assign a **Lab Group** if the job details do not show the metadata summary card. Tap **Open Editor**, then open a
column in the table. Under **Project Session Annotations**, choose the value from an annotation in the same project.
For example, **Homo sapiens** fills the organism field. Check the value and select **Save** to apply it to the job.

![](shot:steps-android/job-project-suggestions)

![](shot:steps-android/job-project-suggestion-saved)

## Submitting a job

**Submit**, at the bottom of the job, sends it for processing. Its status changes from Draft to Submitted, and the
job is no longer yours alone to change: its assigned staff, or the lab group's members with none assigned, take it
from here.

![](shot:steps-android/job-13-submitted)

The export button in the metadata editor toolbar writes the table out as an Excel spreadsheet or an SDRF file.

![](shot:gui-android/jobs-export-menu)

## Job notes

The **Notes** section below Submit is shared between the person who requested the job and the core staff assigned to
it. Use it for handover details, such as where the samples are or which gradient to run. Each note shows who wrote it
and when, with a coloured dot for whether it came from the **Requester** (blue) or **Core Staff** (orange). The key
below the notes description shows which colour is which, and TalkBack reads the role aloud.

If you are both the requester and assigned staff, choose who you are posting as under **Post as**.

![](shot:steps-android/job-notes-01-empty)

Tap **Add note** and choose a text note, photo, video, audio note or sketch.

![](shot:steps-android/job-notes-02-add)

Audio and video notes are transcribed on the device, the same way as session notes (see **Dictation**). Notes work
offline. They are kept in the notebook and sent when the device reconnects, and they are included in notebook backups.
The ⋮ menu on a note crosses it out or deletes it.

![](shot:steps-android/job-notes-03-notes)

## Cancelling a job

**Cancel Job** lives in the overflow menu (⋮), next to Export, rather than alongside Submit: it's not an action you
want within easy reach of the one you tap most.

![](shot:steps-android/job-14-cancel-menu)
