Title: Importing, exporting and validating
Order: 04
Summary: Filling a table from SDRF, Excel or CSV files, exporting it, and checking it against the SDRF format.

## Importing

**Import** on a table offers:

- **Import SDRF File**: reads the samples and columns of an SDRF file into the table. **Override count** uses the
  file's number of samples instead of the table's, and **Apply schema** adds the columns of the SDRF schema the file
  declares.
- **Import Excel Template**: reads a table exported with **Export as Excel** and filled in.
- **Import / Override Columns**: maps the columns of an SDRF, Excel or CSV file onto the table's columns, by name, by
  position or by hand, shows every change before it is made, and creates the columns the table does not have.

In Cupcake, importing into a job's metadata table respects staff-only columns. A submitter's import changes only the
submitter columns and keeps staff-only columns and their values. Staff choose **All columns** or **Submitter columns**
under **Columns to Import** in the **Import** menu.

To fill a new table from an SDRF file:

1. Open the table and choose **Import**, then **Import SDRF File**.

    ![](shot:steps-vanilla/table-05-import-menu)

2. Choose the file and confirm.

    ![](shot:steps-vanilla/table-06-confirm-import)

3. The table now holds the file's samples and columns.

    ![](shot:steps-vanilla/table-07-imported)

## Exporting

**Export** writes the table as an SDRF file, or as an Excel workbook that can be filled in and imported again. The
Excel export can include the value recommendations of your lab groups and a sheet for the sample pools.

![](shot:steps-vanilla/table-08-export-menu)

Turn on **Name Cupcake in the SDRF** in the **Export** menu to record Cupcake in the exported file. Every row gets the
server's Cupcake and its version in `comment[sdrf annotation tool]`, such as `cupcake v0.0.54`, as the SDRF
specification asks annotation tools to be named. A tool already named in the table, including the older
`comment[tool metadata]` column, is replaced. The same choice applies to **Bulk Export SDRF** on the tables list. Your
browser remembers it, and it is off until you turn it on.

**Open in Excel** gives a code that the Cupcake Vanilla add-in for Excel opens the table with: in Excel, open the
add-in, choose **Use Launch Code** and enter the code.

## Editing a table in a spreadsheet

An exported workbook can be edited in Excel, LibreOffice or another spreadsheet editor, and imported again. Its
**main** sheet has one row per sample and one column per field. Columns with recommended values have a dropdown in
each cell: your favourites, marked `[*]`, your lab groups' (`[**]`), and the site's (`[***]`), with **not
applicable** or **not available** where the column allows them. A favourite is shown by its display name, such as
`[50] mouse[**]`; when the workbook is imported, the table gets the favourite's value, such as `mus musculus`. A
value is offered once, at its most personal level. The marks are explained under the samples. Keep the other sheets:
they link the columns back to the table and hold the dropdowns' choices.

1. Open the table, click **Export**, then **Export as Excel**. Under **Lab Group Recommendations**, choose **Selected
   groups** and tick the lab groups whose favourites to offer; yours and the site's are always offered. A table that
   belongs to a lab group has that group already selected. Choose whether to include the sample pools, then click
   **Export Excel**.

    ![](shot:steps-vanilla/excel-01-options)

2. Open the workbook in your spreadsheet editor.

    ![](shot:steps-vanilla/excel-02-opened)

3. To choose a recommended value, select the cell and open its dropdown (Alt+Down), then click the value, for example
   a lab group's **mouse**, the site's **rat** or your own **human**.

    ![](shot:steps-vanilla/excel-03-dropdown)

    ![](shot:steps-vanilla/excel-04-chosen)

4. Type other values into their cells, such as an age. Then save the workbook as .xlsx.

    ![](shot:steps-vanilla/excel-05-typed)

5. In the table, click **Import**, then **Import Excel Template**, and choose the saved workbook.

    ![](shot:steps-vanilla/excel-06-import-menu)

6. Confirm the import. The table shows the values changed in the spreadsheet, each favourite as its value.

    ![](shot:steps-vanilla/excel-07-confirm)

    ![](shot:steps-vanilla/excel-08-imported)

## Validating

**Validate** checks a table against the SDRF format and the schemas you choose: the required columns, the column
headers and the values. **Skip Ontology Validation** is faster but does not look up ontology terms, and **Include
Sample Pools** checks the pools too. Errors must be fixed before the table is valid SDRF; warnings point at possible
problems.

To validate a table:

1. In the list of tables, click the table's **Validate**. **ms proteomics** is chosen at first; add the schemas for
   your samples, such as **human**.

    ![](shot:steps-vanilla/table-validate-01-schemas)

2. Click **Validate**. The results open when the check is done: each error and warning, with what to change.

    ![](shot:steps-vanilla/table-validate-02-results)
