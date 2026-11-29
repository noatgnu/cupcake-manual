Title: Sample metadata
Order: 10
Summary: Metadata tables of jobs, templates, favourites and vocabularies.
Screens: jobs/templates, jobs/column-templates, jobs/favorites, jobs/vocabularies

The metadata tables of jobs follow the SDRF format. Their columns come from templates, their values can be suggested
from vocabularies and favourites, and tables are imported and exported as SDRF or Excel files.

- **Table Templates** are sets of columns that jobs' metadata tables start from.
- **Column Templates** define single columns: their SDRF name, type, ontology and default value.
- **Favorites** keeps values used often, for yourself, a lab group or everyone.
- **Vocabularies** are the term lists that columns suggest values from.

![](shot:gui-cupcake/cupcake-vocabularies)

## Column templates

To add a column template:

1. Click **New Template**.
2. Enter the template's name and its SDRF **Column Name**, such as `characteristics[disease]`. Choose the **Column
   Type**, the **Ontology Type** that suggests values, such as **MONDO Disease**, and a **Default Value**. Click
   **Save**.

    ![](shot:steps-cupcake/column-template-01-new)

3. The template is listed with its column, type and ontology.

    ![](shot:steps-cupcake/column-template-02-listed)

To change a column template, click **Edit template**, change it, and save.

![](shot:steps-cupcake/column-template-03-edit)

To delete one, click **Delete template** and confirm.

![](shot:steps-cupcake/column-template-04-delete)

## Table templates

To build a template from schemas:

1. Click **New Template** and choose **Create from Schemas**.

    ![](shot:steps-cupcake/table-template-01-choice)

2. Enter the template's name and description, and select its schemas: a technology schema, such as **ms
   proteomics**, then the sample or organism schemas, such as **human**. Click **Create Template**.

    ![](shot:steps-cupcake/table-template-02-schemas)

3. The template is listed with its number of columns.

    ![](shot:steps-cupcake/table-template-03-listed)

To create a table from a template:

1. Click **Create metadata table from this template** in the template's actions.
2. Enter the table's name and number of samples, and click **Create Table**. The table gets the template's columns.

    ![](shot:steps-cupcake/table-template-04-table)

## Favourites

To add a favourite:

1. Click **Add Favorite**.
2. Enter the **Column Name**, such as `organism`, and the **Column Type**, such as `characteristics[organism]`.
3. Click **Edit** beside **Value**, enter the value, such as `homo sapiens`, and save it.
4. Optionally enter a **Display Value**, choose the **Scope**, and click **Create Favorite**.

    ![](shot:steps-cupcake/favourite-01-new)

The favourite is listed and offered when you fill in that column.

![](shot:steps-cupcake/favourite-02-listed)

To delete a favourite, click its delete button and confirm.

![](shot:steps-cupcake/favourite-03-delete)


In a job's metadata table, **Import** reads an SDRF or Excel file, **Export** writes one, **Validate SDRF** checks the
table, and **Search & Replace** replaces values. Columns marked **Staff Only** are filled in by staff. The Cupcake
Vanilla manual describes these tables in detail.
