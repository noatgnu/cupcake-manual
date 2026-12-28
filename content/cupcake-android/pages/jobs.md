Title: Instrument jobs
Order: 04
Summary: Submitting samples to be run on an instrument, with their metadata table.

Use an instrument job to request sample analysis. Each job has a metadata table describing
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

### Staff-only and submitter columns

Every column in a job's metadata table is either a submitter column or a staff-only column. **Submitter columns**
describe the samples, and the person who requested the job fills them in. **Staff-only columns** hold what the core
facility records, such as instrument settings. Only site staff, the staff assigned to the job, and members of the lab
group processing the job can edit them. Everyone working on the job can see both.

Staff-only columns are set on the table template in the web app or the iPhone, iPad, and Mac app, and job tables created
from that template copy the setting:

1. The job's metadata summary counts its staff-only columns.

    ![](shot:steps-android/staff-columns-03-summary)

2. As the submitter, open the editor and tap **Staff** under the filter. Staff-only cells show a lock and their values
   cannot be changed. Every other column stays editable.

    ![](shot:steps-android/staff-columns-04-submitter-view)

3. As core staff on the job, the same columns are editable. **User** shows only the submitter columns.

    ![](shot:steps-android/staff-columns-05-staff-view)

Changing a template only affects tables created from it afterwards. Imports and attached local SDRF files from the
submitter only write submitter columns, so staff-only columns and their values are kept.

### Importing an SDRF file

To fill a job's table from an SDRF file:

1. In the metadata editor, open the **⋮** menu and choose **Import SDRF File…**. On a tablet, use the import button in
   the toolbar.
2. Turn on **Replace Existing Data** to replace the table's columns with the file's. Leave it off to merge the file's
   values into the table.
3. Tap **Choose File** and pick the file.

The import runs on the server, and the table refreshes when it finishes. **Async Tasks** shows its progress. An
import needs a connection.

As core staff on the job, you also choose which columns the import may change under **Columns to Import**: **User
Columns Only**, **Staff Columns Only**, or **All Columns**. It starts at **User Columns Only**, so an import never
overwrites the staff-only columns unless you ask for it.

![](shot:steps-android/staff-columns-06-import-scope)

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

## Standalone SDRF files without signing in

You can open, create, edit, and validate `.sdrf.tsv` files on Android without signing in to a Cupcake server. Tap
**SDRF Metadata Editor** (or **SDRF Editor** on tablets) next to **Continue Offline** on the start screen, or tap the
local SDRF files button in the **Jobs** top bar when signed in.

![](shot:steps-android/local-sdrf-01-browser)

Tap **From Template** to start offline from one of the 14 bundled `sdrf-pipelines` schemas, **New Blank** for a minimal
table, or **Open SDRF File** to pick an `.sdrf.tsv` file through the Android document picker.

![](shot:steps-android/local-sdrf-02-template)

Standalone files open in the same editor (**Groups**, **Sample**, and **Map** on phones; **Grid** and **Grouped** on
tablets) with offline column validation, imported ontology pack checks, **Attention** filtering, **Undo** and **Redo**,
**Copy TSV**, **Paste TSV**, and **Find & Replace**. Server-only options such as staff-only filters, project
suggestions, favourites, and sync conflicts stay hidden. Tap the save icon in the top bar and choose **Export TSV** to
export the file at any time. The same menu has **Name Cupcake in the SDRF**.

![](shot:steps-android/local-sdrf-03-editor)

### Attaching a local SDRF file to a job

Once signed in to a Cupcake server, tap the attach icon in the standalone editor's top bar. Pick an existing cached job
or create a new job (online or offline). A warning icon marks jobs that already have a metadata table or a pending
local file.

![](shot:steps-android/local-sdrf-04-attach-sheet)

If the chosen job already has a metadata table or a pending local file, Cupcake always asks before replacing it.
Attaching replaces the job's submitter columns and sample rows with your file. Columns that core staff marked
staff-only, and their values, are always kept. If your file has values in columns that are staff-only on that job, the
prompt names them, and those values are not uploaded.

![](shot:steps-android/local-sdrf-05-replace-prompt)

The attach queues in the outbox and the local file shows **Waiting to attach** until it runs. You can keep editing the
file in the meantime.

![](shot:steps-android/local-sdrf-06-waiting)

The job screen shows the local file as its pending table. **Open Pending SDRF Editor** opens the same file, and editing
it updates the queued snapshot before upload.

![](shot:steps-android/local-sdrf-07-pending-job)

- When the device is online, Cupcake creates the job's metadata table if needed and imports the SDRF file. Once
  complete, the job switches to the server table, edits made while the upload was in flight are carried over, and the
  local copy stays on your device marked **Attached to** the job.
- If the job turns out to have a metadata table on the server that your device had not seen yet, the upload stops and
  moves to **Sync Issues**. **Retry** replaces the server table with your file; **Discard** keeps the server table.
- If the server rejects the file or you no longer have access to the job, the upload moves to **Sync Issues** with
  **Retry** and **Discard**, and the local file reverts to an unattached copy.
- Deleting a local file that is waiting to attach also cancels its queued upload.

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

To export the table as an Excel spreadsheet or an SDRF file, open the **⋮** menu in the metadata editor toolbar and
choose **Export as Excel** or **Export as SDRF**. On a tablet, use the export button in the toolbar.

Turn on **Name Cupcake in the SDRF** in the export menu to record the app in the exported file: every row's
`comment[sdrf annotation tool]` gets the app and its version, such as `cupcake-android v1.1`, as the SDRF specification
asks annotation tools to be named. A tool already named in the file, including the older `comment[tool metadata]`
column, is replaced. Cupcake remembers the choice, and it is off until you turn it on.

![](shot:steps-android/sdrf-export-annotation-tool)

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
