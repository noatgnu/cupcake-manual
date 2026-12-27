Title: Instrument jobs
Order: 04
Summary: Submitting samples to be run on an instrument, with their metadata table.

An instrument job asks the staff running an instrument to run your samples. Each job has a metadata table describing
its samples, following the SDRF format. The **Jobs** tab lists them in the sidebar, searchable by name, with **Mode**
and **Status** filters.

![](shot:gui-macos/jobs-list)

## Creating a job

1. Choose **File > New Job...** (or click `+` in the toolbar) to open **New Job**, name the job, and choose its type.

    ![](shot:steps-macos/job-01-create)

    ![](shot:steps-macos/job-02-filled)

2. Selecting the job opens it as a draft. Until it is submitted, only you can change it.

    ![](shot:steps-macos/job-03-draft)

3. Enter the **Funder** and **Cost Center**, then click **Save Details**.

    ![](shot:steps-macos/job-04-funding)

4. Under **Lab Group**, select the lab group that will process the job, then click **Assign Staff** to choose who from
   the group will run it.

    ![](shot:steps-macos/job-05-labgroup-staff)

5. Under **Metadata Table**, click **Create from Template** (or create a blank table), set **Sample Count**, and choose
   a template.

    ![](shot:steps-macos/job-06-create-table)

## Metadata editor

Once a metadata table is attached, the job detail shows a summary card with the table name, sample count, column count,
required empty cells, and staff-only column count instead of listing every column inline.

![](shot:steps-macos/metadata-editor-01-summary)

Click **Open Editor** to open the **Metadata Table** in its own window.

### Grid and Grouped layouts

Switch between **Grid** and **Grouped** layouts from the window toolbar (your choice is remembered on this Mac):

- **Grid** displays a spreadsheet with a frozen sample-name column and a pinned column header row so headers stay in
  view while scrolling large tables. Click a cell to edit it with ontology autocomplete, favourites, and project
  session suggestions, or use `Shift`-click and **Select Range** to work across multiple cells.

    ![](shot:steps-macos/metadata-editor-02-grid)

- **Grouped** organizes each column by its distinct values and the sample ranges that share them. Columns where every
  sample differs collapse into a single expandable row such as **13 different values**.

    ![](shot:steps-macos/metadata-editor-03-grouped)

### Column rules, validation, and Needs attention

- Locked tables open read-only. Read-only, hidden, and staff-only columns stay locked unless you have permission to
  edit staff-only metadata on the job.
- Required cells are flagged when empty, and values are validated against column validators, allowed choices, units,
  and any imported offline ontology packs.
- Toggle **Needs attention** to show only columns with empty required cells, invalid values, or sync conflicts.
- Use **Filter columns** to search by column name, or the staff-only filter when staff-only columns are present.

### Spreadsheet tools and keyboard shortcuts

The spreadsheet tools bar and the macOS **Edit** menu work together on the grid:

- **Select Range**, **Fill Down** (`⌘D`, copying from the top of a range or from the cell above when a single cell is
  selected), **Fill Series** (numbering samples in sequence), and **Clear** (`Delete`).
- **Copy TSV** (`⌘C`) and **Paste TSV** (`⌘V`) exchange tab-separated values with Excel or other spreadsheets. Pasting
  opens a preview that flags invalid or locked cells before anything is written.

    ![](shot:steps-macos/metadata-editor-04-paste-preview)

- **Find & Replace** (`⌘F`) previews every matching cell across the current column or the whole table before replacing.

    ![](shot:steps-macos/metadata-editor-05-find-replace)

- **Undo** (`⌘Z`) and **Redo** (`⇧⌘Z`) step back and forward through edits made during the session. Arrow keys, `Tab`,
  `Return`, `Escape`, and `⌘A` move and act on the grid selection without interfering with text entry when typing in
  the column filter field.

Edits apply locally immediately and merge into one queued bulk change per column while offline, marking only the edited
cells as waiting to sync. If a column changed on the server before your edit syncs, **Sync Issues** offers **Keep Mine** to
send your changes anyway, or **Use Server** to take the server's version.

Use **Sample Pools**, the import menu, and the export menu in the window toolbar to pool samples, import SDRF files, or
export the table as an **SDRF** file or an **Excel** spreadsheet.

![](shot:steps-macos/job-08-export-menu)

## Using metadata from a project session

Choose a **Project** when creating the job, or change it from the job details. In **Edit Session**, select the same
project under **Projects**. A session can belong to several projects.

![](shot:steps-macos/job-project-assignment)

Click **Open Editor**, then open a column in the job's metadata table. Under **Project Session Annotations**, choose
the value from an annotation in the same project. For example, **Homo sapiens** fills the organism field. Check the
value and select **Save** to apply it to the job.

![](shot:steps-macos/job-project-suggestions)

![](shot:steps-macos/job-project-suggestion-saved)

## Job notes

The **Notes** section at the bottom of a job is shared between the person who requested the job and the core staff
assigned to it. Use it for handover details, such as where the samples are or which gradient to run. Each note shows
who wrote it and when, with a coloured dot for whether it came from the **Requester** or **Core Staff**. The
key below the notes shows which colour is which; hover over a dot to see its role.

If you are both the requester and assigned staff, choose who you are posting as under **Post As**.

![](shot:steps-macos/job-notes-01-empty)

Click **Add Note...** and choose **Text**, **Photo**, **Video**, **Sketch** or **Audio**.

![](shot:steps-macos/job-notes-02-add)

Audio and video notes are transcribed on this Mac, the same way as session notes (see **Dictation**). Notes work
offline. They are kept in the notebook and sent when the Mac reconnects, and they are included in notebook backups.
Right-click a note to cross it out or delete it.

![](shot:steps-macos/job-notes-03-notes)

## Submitting or cancelling a job

Click **Submit** to send the job for processing. Its status changes from **Draft** to **Submitted**, and its assigned
staff (or the lab group's members when none are assigned) take it from there. **Cancel Job** cancels an active job.

![](shot:steps-macos/job-09-submitted)
