Title: Editing a table
Order: 03
Summary: Columns, values, auto-fill, replacing values, and sample pools in a metadata table.
Screens: metadata-tables/:id, metadata-tables/:id/:mode

Opening a table shows its information (sample count, columns, owner, lab group, version, and whether it is locked or
published) and its contents, as a **List** of columns or as a **Table** of samples by columns.

![](shot:steps-vanilla/table-04-empty-table)

![](shot:gui-vanilla/vanilla-table-editor)

## Columns

**Add Column** adds a column from a column template; columns follow the order of the table's SDRF schemas, and
**Reorder** restores that order. Drag a column to move it. Each column is marked when it is required, read-only,
hidden or filled automatically.

A column's actions:

- **Edit default value**: the value of every sample that has no value of its own.
- **Auto-fill values**: fill samples from a template such as `sample {n}` or a numeric range (**Basic**), or generate
  combinations of several columns' values for many samples (**Advanced**).
- **Edit column settings**: its template, type, ontology, and whether it is mandatory, hidden, read-only or staff only.
  **Advanced Mode** shows the ontology and the column's options; a required column is marked **Required**.

    ![](shot:steps-vanilla/table-settings-01-column)
- **View column history**: every change, with its old and new values.

**Filter columns** shows only the columns whose names match, and the list's headers sort it by position, name, type
or value. Columns can be dragged only while the list shows them in their order, unfiltered.

To add a column and fill it:

1. Click **Add Column**, search for the column's template, such as `developmental stage`, and select it. Each
   template shows the schema it comes from, such as **human schema**.

    ![](shot:steps-vanilla/table-column-01-add)

2. Click **Add Column**. Switch to **List** to see the columns with their actions.

    ![](shot:steps-vanilla/table-column-02-list)

   **View column details** opens the column's details under its row: its template, ontology, default value and
   settings. Click it again to close them.

    ![](shot:steps-vanilla/table-column-02b-details)

3. Click the column's **Edit default value**, enter the value, and click **Save Value**. **Apply to Samples** has every
   sample selected.

    ![](shot:steps-vanilla/table-column-03-value)

4. **View column history** shows each change, with its old and new values.

    ![](shot:steps-vanilla/table-column-04-history)

To auto-fill a column:

1. Click the column's **Auto-fill values**. On **Basic**, choose **Template** and enter the value; `{sample_index}`
   numbers the samples, as in `run {sample_index}`. **Numeric Range** counts up from a start value instead. Choose the
   samples under **Apply to Samples**; all are selected at first.

    ![](shot:steps-vanilla/table-autofill-01)

2. Click **Apply to 13 samples** (the button counts the samples chosen). Each sample gets its own value.

    ![](shot:steps-vanilla/table-autofill-02-done)

**Advanced** generates the values of several columns for many samples from template samples, as combinations, in
sequence or interleaved; click **Apply** to fill them.

To hide a column, click its hide button; it is marked **Hidden**. Click it again to show the column.

![](shot:steps-vanilla/table-column-05-hidden)

To remove a column, click its remove button in the **Table** view and confirm. This removes its data too.

![](shot:steps-vanilla/table-column-06-remove)

## Values

![](shot:steps-vanilla/table-edit-01-table)

To change one sample's value:

1. Click the cell. An age has its own editor for years, months and days.

    ![](shot:steps-vanilla/table-edit-02-value)

2. Click **Save Value**. Only that sample changes.

    ![](shot:steps-vanilla/table-edit-03-changed)

Click a cell to edit its value. The editor suggests terms from the column's ontology as you type, offers your
favourite values and those of your lab group, and has quick choices such as **Not Applicable** and **Not Available**.
Columns such as modifications, cleavage agents, ages, spiked compounds and m/z ranges have a structured editor that
writes the SDRF value for you; turn it off to type the value directly. **Apply to Samples** writes the value to
several samples at once, and **Add to Favorites** keeps it for later; see [Favourites]({filename}favourites.md).

**Replace** replaces every cell holding exactly one value, in one column or all of them, and optionally in the sample
pools. It cannot be undone.

To correct a value everywhere:

1. Click **Replace**. Enter the value to find and its replacement, choose the column or leave **All Columns**, and
   choose whether to update the sample pools too.

    ![](shot:steps-vanilla/table-replace-01)

2. Click **Replace All**. The table shows the new value.

    ![](shot:steps-vanilla/table-replace-02-done)

## Sample pools

A pool is a sample made by mixing other samples, such as a TMT reference channel. In the SDRF file it is its own row:
its pooled sample value lists its samples' source names (`SN=a;SN=b`), and its other fields are filled in for you:

- a value its samples share is copied, such as the organism or the instrument;
- a sample property they differ in, such as age or biological replicate, is `pooled`;
- a run field they differ in, such as the label or data file, is left empty for the pool's own value. The pool is
  its own run, so its label and data file are not its samples'.

A sample is **Pooled Only** when it exists only inside the pool: it has no row of its own in the exported file. It is
**Pooled & Independent** when it is also run on its own. A row whose pooled sample value is just `pooled`, a pool
whose samples are not known, is kept as an ordinary sample.

To create a pool:

1. Click **Create Pool**, name the pool, mark it as a reference pool if it is one, and tick its samples. Ticked
   samples are Pooled Only.

    ![](shot:steps-vanilla/table-pool-01-new)

2. To have them run on their own as well, click **Pooled & Independent**; **Pooled Only** moves them back. Click
   **Create Pool**.

    ![](shot:steps-vanilla/table-pool-01b-assigned)

3. In the **Sample Pool Table**, click the pool's empty run fields, such as its data file or label, and enter its
   own values.

    ![](shot:steps-vanilla/table-pool-02-own-run)

The pool is listed with its values. It is exported as its own row.

![](shot:steps-vanilla/table-pool-03-pools)

## The table itself

**Edit** changes the table's name, description, sample count, version and lab group.

![](shot:steps-vanilla/table-details-01-edit)

**Delete Table**, under the table's menu, removes the table with its columns, values and pools after you confirm.

![](shot:steps-vanilla/table-details-02-delete)
