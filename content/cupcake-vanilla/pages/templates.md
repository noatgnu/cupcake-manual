Title: Templates
Order: 06
Summary: Column templates and table templates, and creating tables from them.
Screens: metadata-templates, column-templates, metadata-table-templates

## Column templates

A column template defines a column: its SDRF column name, such as `characteristics[organism]`, its type, its ontology
for suggestions, a default value, and who can use it (only you, a lab group, or everyone). Built-in templates come
from the SDRF schemas; you can add your own.

![](shot:gui-vanilla/vanilla-column-templates)

**Column Templates** searches templates by name, schema, lab group and visibility. The grouped view gathers the
templates of the same column name. **New Template** creates one; each template's actions edit, duplicate or delete it.

To add a column template:

1. Click **New Template**.
2. Enter the template's name and its SDRF **Column Name**, such as `characteristics[disease]`. Choose the **Column
   Type**, the **Ontology Type** that suggests values, such as **MONDO Disease**, and a **Default Value**. Click
   **Save**.

    ![](shot:steps-vanilla/column-template-01-new)

3. The template is listed with its column, type and ontology.

    ![](shot:steps-vanilla/column-template-02-listed)

To change a column template, click **Edit template**, change it, and save.

![](shot:steps-vanilla/column-template-03-edit)

To delete one, click **Delete template** and confirm.

![](shot:steps-vanilla/column-template-04-delete)

## Table templates

A table template is a set of columns to start tables from.

![](shot:gui-vanilla/vanilla-table-templates)

- **Create from Schemas** builds a template from SDRF schemas: a technology schema as the base, with sample or
  organism and experiment schemas added as needed.
- **Manual Configuration** starts an empty template that you add columns to.

A template can belong to a lab group, and can be the default template for new tables. Its actions create a table from
it, edit, duplicate or delete it, reorder its columns by schema, and add the columns its schemas have gained since.

To build a template from schemas:

1. Click **New Template** and choose **Create from Schemas**.

    ![](shot:steps-vanilla/table-template-01-choice)

2. Enter the template's name and description, and select its schemas: a technology schema, such as **ms
   proteomics**, then the sample or organism schemas, such as **human**. Click **Create Template**.

    ![](shot:steps-vanilla/table-template-02-schemas)

3. The template is listed with its number of columns.

    ![](shot:steps-vanilla/table-template-03-listed)

To create a table from a template:

1. Click **Create metadata table from this template** in the template's actions.
2. Enter the table's name and number of samples, and click **Create Table**. The table gets the template's columns.

    ![](shot:steps-vanilla/table-template-04-table)
