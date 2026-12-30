Title: Instrument jobs
Order: 04
Summary: Submitting samples to be run on an instrument, with their metadata table.

Use an instrument job to request sample analysis. Each job has a metadata table describing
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

## Changing job details

Click **Edit Job Details…** on a job to change its name, number of samples, search engine and version, method, and
location. It needs a connection to the server. If you can't edit the job, the details are shown read-only.

The button next to **Search Engine** and **Version** lists the values you used on your earlier jobs. Pick one or type a
new value. Leave a field empty to clear it, then click **Save**.

![](shot:steps-macos/job-details-01-suggestions)

![](shot:steps-macos/job-details-02-filled)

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

### Staff-only and submitter columns

Every column in a job's metadata table is either a submitter column or a staff-only column. **Submitter columns**
describe the samples, and the person who requested the job fills them in. **Staff-only columns** hold what the core
facility records, such as instrument settings. Only site staff, the staff assigned to the job, and members of the lab
group processing the job can edit them. Everyone working on the job can see both.

Staff-only columns usually come from the table template, so set them once and every new job table inherits them:

1. Choose **Window > Metadata Table Templates** (or **Table Templates** in the Jobs toolbar) and pick a template. Click
   **Edit**, then **Select**, and tick the columns core staff fill in.

    ![](shot:steps-macos/staff-columns-01-template-select)

2. Click **Staff Only**. The columns get an orange shield. Click **Done** to leave multi-select. **Clear Staff Only**
   turns the setting off again.

    ![](shot:steps-macos/staff-columns-02-template-marked)

3. Job tables created from the template afterwards copy the setting. The job's metadata summary counts its staff-only
   columns.

    ![](shot:steps-macos/staff-columns-03-summary)

4. As the submitter, open the editor and choose **Staff** under **Show**. Staff-only cells show a lock and their values
   cannot be changed. Every other column stays editable.

    ![](shot:steps-macos/staff-columns-04-submitter-view)

5. As core staff on the job, the same columns are editable. **User** shows only the submitter columns.

    ![](shot:steps-macos/staff-columns-05-staff-view)

Changing a template only affects tables created from it afterwards. Imports and attached local SDRF files from the
submitter only write submitter columns, so staff-only columns and their values are kept.

As core staff on the job, you choose what an import writes. In the import menu in the window toolbar, **Columns to
Import** offers **User Columns Only**, **Staff Columns Only**, or **All Columns**. It starts at **User Columns Only**,
so an import never overwrites the staff-only columns unless you ask for it.

![](shot:steps-macos/staff-columns-06-import-scope)

### Spreadsheet tools and keyboard shortcuts

The spreadsheet tools bar and the macOS **Edit** menu work together on the grid:

- **Select Range**, **Fill Down** (`⌘D`, copying from the top of a range or from the cell above when a single cell is
  selected), **Fill Series** (numbering samples in sequence), and **Clear** (`Delete`).
- **Copy TSV** (`⌘C`) and **Paste TSV** (`⌘V`) exchange tab-separated values with Excel or other spreadsheets. Pasting
  opens a preview that flags invalid or locked cells before anything is written.

    ![](shot:steps-macos/metadata-editor-04-paste-preview)

- **Find & Replace** (`⌘F`) previews every matching cell across the current column or the whole table before replacing.

    ![](shot:steps-macos/metadata-editor-05-find-replace)

- **Settings**, in a column header's menu, changes the column's SDRF name, type and ontology type, and its
  **Mandatory**, **Hidden**, **Read Only** and **Staff Only** flags.
- **Autofill**, in a column header's menu, fills that column. **Basic** writes a **Template** into the samples you
  choose, where `{sample_index}` (or `{index}`, `{n}`) is each sample's number, as in `run {sample_index}.raw`, or a
  **Range** that counts up from a start value. **Advanced** fills several columns at once for the first samples of the
  table from **Variations** (a range, a list of values, or a pattern such as `F{i}`), combined by the **Fill Strategy**:
  every combination in turn, each column cycling through its own values, or interleaved. **Advanced** works on the
  server, so you need to be online.

- **Undo** (`⌘Z`) and **Redo** (`⇧⌘Z`) step back and forward through edits made during the session. Arrow keys, `Tab`,
  `Return`, `Escape`, and `⌘A` move and act on the grid selection without interfering with text entry when typing in
  the column filter field.

Edits apply locally immediately and merge into one queued bulk change per column while offline, marking only the edited
cells as waiting to sync. If a column changed on the server before your edit syncs, **Sync Issues** offers **Keep Mine** to
send your changes anyway, or **Use Server** to take the server's version.

Use **Sample Pools**, the import menu, and the export menu in the window toolbar to pool samples, import SDRF files, or
export the table as an **SDRF** file or an **Excel** spreadsheet.

Turn on **Name Cupcake in the SDRF** in the export menu to record the app in the exported file: every row's
`comment[sdrf annotation tool]` gets the app and its version, such as `cupcake-macos v1.1`, as the SDRF specification
asks annotation tools to be named. A tool already named in the file, including the older `comment[tool metadata]`
column, is replaced. Cupcake remembers the choice, and it is off until you turn it on.

![](shot:steps-macos/job-08-export-menu)

### Validating against SDRF schemas

the **Table Tools** menu (the wrench) in the Metadata Table window's toolbar, or under the toolbar's overflow button when the window is narrow holds three tools for the whole table. **Validate SDRF…** asks the server to check the table against the
SDRF schemas you pick. **Ms Proteomics** is picked to start with. **Check SDRF format** also checks column names and
value formats, **Include sample pools** checks the pooled samples too, and **Skip ontology lookups (faster)** does not
check ontology terms. Click **Validate**.

![](shot:steps-macos/table-tools-01-validate-setup)

The check runs on the server, so you can close the sheet while it works. The report shows how many schemas passed,
then every problem under its schema with the row, column, value, and a suggested fix where the schema gives one. Open
it again later from **Async Tasks** with **View Report** on the finished task.

![](shot:steps-macos/table-tools-02-validate-report)

### Overriding columns from a file

**Override Columns from File…** replaces whole columns with the values in a TSV, CSV, or Excel file that has one row
per sample, in the same order as the table.

1. Under **Initial mapping**, choose **Match by column name**, **Match by position**, or **Map nothing (choose each
   column)**. Choose whether to **Update default values**, **Update per-sample values**, and **Normalise ontology terms
   when applying**, then click **Choose File…**.
2. Each file column shows where it will go. Pick a different table column, **Create new column**, or **Ignore**. A
   table column can only take one file column.

    ![](shot:steps-macos/table-tools-03-override-mapping)

3. **Preview** lists the columns that will change and the columns that will be added, with any warnings, such as the
   file and table having different numbers of samples. Nothing is saved yet.

    ![](shot:steps-macos/table-tools-04-override-preview)

4. **Apply** saves the changes and reloads the table.

### Reordering columns by schema

**Reorder by Schema…** puts the columns in the order the chosen SDRF schemas define. Columns no schema mentions keep
their order at the end. Table templates have the same action in their toolbar.

![](shot:steps-macos/table-tools-05-reorder)

## Creating a table from a template

A table template gives a new metadata table its starting columns. To start a table that isn't attached to a job, open
**Metadata Tables** in the **Jobs** toolbar, then click the **+** above the table list.

1. Pick the **Template**, type a **Table Name**, and set the **Number of Samples**. A description is optional. Choose a
   **Lab Group** to share the table with that group.

    ![](shot:steps-macos/table-from-template-01)

2. **Create** makes the table with the template's columns and opens it, ready to fill in.

    ![](shot:steps-macos/table-from-template-02)

A template you open from **Table Templates** has the same action in its toolbar, with that template already picked.

## Standalone SDRF files without signing in

You can open, create, edit, and validate `.sdrf.tsv` files on your Mac without signing in to a Cupcake server. Click
**SDRF Metadata Editor** next to **Continue Offline** on the sign-in screen, choose **File > SDRF Metadata Editor...**,
or click the local SDRF files button in the **Jobs** toolbar when signed in.

![](shot:steps-macos/local-sdrf-01-browser)

Click **New from SDRF Template** to start offline from one of the 14 bundled `sdrf-pipelines` schemas, **New Blank
SDRF** for a minimal table, or **Open SDRF File...** to open a normal `.sdrf.tsv` document from Finder.

![](shot:steps-macos/local-sdrf-02-template)

Standalone documents open in the same **Grid** and **Grouped** editor with offline column validation, imported ontology
pack checks, **Needs attention**, spreadsheet tools, keyboard shortcuts, and an export menu in the toolbar with **Export
TSV** and **Name Cupcake in the SDRF**. Server-only controls such as staff-only filters, project suggestions,
favourites, and sync conflicts stay hidden.

![](shot:steps-macos/local-sdrf-03-editor)

### Attaching a local SDRF file to a job

Once you are signed in to a Cupcake server, click **Attach to Job** in the document window toolbar. Choose an existing
cached job or create a new job (including offline). A warning icon marks jobs that already have a metadata table or a
pending local file.

![](shot:steps-macos/local-sdrf-04-attach-sheet)

If the target job already has a metadata table or a pending local file, Cupcake always asks before replacing it.
Attaching replaces the job's submitter columns and sample rows with your file. Columns that core staff marked
staff-only, and their values, are always kept. If your file has values in columns that are staff-only on that job, the
prompt names them, and those values are not uploaded.

![](shot:steps-macos/local-sdrf-05-replace-prompt)

The attach operation queues in the outbox and the document window shows **Waiting to attach** until it runs. You can
keep editing the file in the meantime.

![](shot:steps-macos/local-sdrf-06-waiting)

The job detail shows the local file as its pending table. **Open Pending SDRF Editor** opens the same file, and edits
you make before upload update the queued snapshot.

![](shot:steps-macos/local-sdrf-07-pending-job)

- When the Mac is online, Cupcake creates the job's metadata table if needed and imports the SDRF file. Once complete,
  the job switches to the server table, edits made while the upload was in flight are carried over, and the local copy
  stays on your Mac marked **Attached to** the job.
- If the job turns out to have a metadata table on the server that your Mac had not seen yet, the operation stops and
  moves to **Sync Issues**. **Retry** replaces the server table with your file; **Discard** keeps the server table.
- If the server rejects the file or you do not have permission on the job, the operation moves to **Sync Issues** with
  **Retry** and **Discard**, and the local file reverts to an unattached copy.
- Deleting a local file that is waiting to attach also cancels its queued upload.

## Using metadata from a project session

Choose a **Project** when creating the job, or change it from the job details. In **Edit Session**, select the same
project under **Projects**. A session can belong to several projects.

![](shot:steps-macos/job-project-assignment)

Click **Open Editor**, then open a column in the job's metadata table. Under **Project Session Annotations**, choose
the value from an annotation in the same project. For example, **Homo sapiens** fills the organism field. Check the
value and select **Save** to apply it to the job.

![](shot:steps-macos/job-project-suggestions)

![](shot:steps-macos/job-project-suggestion-saved)

## Lab groups

Click the lab groups button (three people) in the **Jobs** toolbar to open the **Lab Groups** window, then select a group to see its members and settings.

### Pending invitations

On a group you manage, **Pending Invitations** lists the invitations nobody has answered yet, with who sent each one.
**Cancel Invite** withdraws an invitation after you confirm with **Cancel Invitation**, so the link in that email no
longer joins the group.

![](shot:steps-macos/lab-group-invitations-01)

## Booking an instrument for a job

The **Bookings** section, above the notes, lists the instrument time booked for the job, with each booking's
instrument and start time. To add one, click **Book Instrument**, pick the instrument, set the start and end time, and enter a
description. Only instruments that are enabled and accept bookings are offered. Saving books the instrument and sets
it as the job's instrument, so the **Instrument** line near the top of the job names it.

Booking needs the job to be synced, to have a metadata table, and to belong to one of your lab groups. A booking made
on another device or in the web app appears here the next time the job is opened. If the booked instrument is later
deleted, the booking shows a Missing badge instead of its name.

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
