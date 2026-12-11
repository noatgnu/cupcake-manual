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

## The metadata table

Tap **Open Full Table View** to review and edit every column and sample row in **List** or **Table** layout, filter
columns, and edit individual cells with ontology autocomplete.

![](shot:steps-ios/job-07-metadata-populated)

The export menu in the toolbar writes the table out as an **SDRF** file or an **Excel** spreadsheet.

![](shot:steps-ios/job-08-export-menu)

## Using metadata from a project session

Choose a **Project** when creating the job, or change it from the job details. In **Edit Session**, select the same
project under **Projects**. A session can belong to several projects.

![](shot:steps-ios/job-project-assignment)

Open a column in the job's metadata table. Under **Project Session Annotations**, choose the value from an
annotation in the same project. For example, **Homo sapiens** fills the organism field. Check the value and select
**Save** to apply it to the job.

![](shot:steps-ios/job-project-suggestions)

![](shot:steps-ios/job-project-suggestion-saved)

## Submitting or cancelling a job

Tap **Submit** to send the job for processing. Its status changes from **Draft** to **Submitted**, and its assigned
staff (or the lab group's members when none are assigned) take it from there. **Cancel Job** cancels an active job.

![](shot:steps-ios/job-09-submitted)
