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

The table's fields can be added, edited or removed inline, and samples can be pooled.

![](shot:steps-android/job-11-metadata-populated)

**Add Metadata Field** and **Sample Pools** sit below the table.

![](shot:steps-android/job-12-metadata-bottom)

## Using metadata from a project session

Choose a **Project** when creating the job, or change it from the job details. In **Edit Session**, select the same
project under **Projects**. A session can belong to several projects.

![](shot:steps-android/job-project-assignment)

Assign a **Lab Group** if the job details do not show the metadata table. Open a column in the table. Under
**Project Session Annotations**, choose the value from an
annotation in the same project. For example, **Homo sapiens** fills the organism field. Check the value and select
**Save** to apply it to the job.

![](shot:steps-android/job-project-suggestions)

![](shot:steps-android/job-project-suggestion-saved)

## Submitting a job

**Submit**, at the bottom of the job, sends it for processing. Its status changes from Draft to Submitted, and the
job is no longer yours alone to change: its assigned staff, or the lab group's members with none assigned, take it
from here.

![](shot:steps-android/job-13-submitted)

The export button writes the table out as an Excel spreadsheet or an SDRF file.

![](shot:gui-android/jobs-export-menu)

## Cancelling a job

**Cancel Job** lives in the overflow menu (⋮), next to Export, rather than alongside Submit: it's not an action you
want within easy reach of the one you tap most.

![](shot:steps-android/job-14-cancel-menu)
