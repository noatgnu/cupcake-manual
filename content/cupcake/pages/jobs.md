Title: Instrument jobs
Order: 09
Summary: Submitting samples to be run on an instrument, with their metadata, and following the job.
Screens: jobs, jobs/submit, jobs/:id

An instrument job asks the staff running an instrument to run your samples. Each job has a metadata table describing
its samples.

![](shot:gui-cupcake/cupcake-jobs)

## Submitting a job

**Submit New Job** walks through the submission:

1. **Job & Project**: name the job, and choose a project or create one.

    ![](shot:steps-cupcake/job-01-title)

2. **Lab Group & Staff**: choose the lab group and the staff who will run the job, and enter the funder and cost
   centre.

    ![](shot:steps-cupcake/job-02-lab-group)

3. **Samples**: enter the number of samples, which is the number of rows in the metadata table.

    ![](shot:steps-cupcake/job-03-samples)

4. **Template**: choose the metadata table template for the samples.

    ![](shot:steps-cupcake/job-04-template)

5. **Review & Submit**: create the metadata table, fill in its columns, and submit.

    ![](shot:steps-cupcake/job-05-review)

    ![](shot:steps-cupcake/job-06-ready)

    ![](shot:steps-cupcake/job-07-submitted)

## Carrying on with a draft

Until it is submitted, a job is a draft that only you can change.

1. Open **Jobs**, search for the job and select it.

    ![](shot:steps-cupcake/job-09-draft)

2. Click **Continue Editing Draft**. The submission opens where you left it.

    ![](shot:steps-cupcake/job-10-continue)

A draft can be started at the beginning of an experiment and filled in as it goes: every value entered in its
metadata table is saved straight away, and the job is only sent for processing when you click **Submit**.

## Changing the number of samples in a draft

1. Go back to **Samples**, enter the new number and click **Save & Continue**.

    ![](shot:steps-cupcake/job-14-more-samples)

2. With more samples, rows are added to the metadata table, with each column's default value. With fewer, choose
   the samples to remove; the others keep their values. **Cancel** keeps the number of samples as it was.

    ![](shot:steps-cupcake/job-15-remove)

    ![](shot:steps-cupcake/job-16-chosen)

To give the metadata table more room, click the arrow at the top of **Submission Steps** to hide the steps; click it
again to show them.

![](shot:steps-cupcake/job-17-collapsed)

## After submitting

After submission, the job is changed by the people who run it: its assigned staff or, with none assigned, the members
of its lab group, and site staff. If you are one of them, you can change jobs you submitted yourself.

They fill in the columns only they edit, such as the instrument settings.

![](shot:steps-cupcake/job-08-staff-columns)

To change the job's details:

1. Open the job and click **Edit Job Details**.
2. Change the details, such as the method or where it runs, and click **Save**.

    ![](shot:steps-cupcake/job-14-staff-edit)

**Instrument Jobs** lists jobs by status (draft, submitted, pending, in progress, completed, cancelled) and type.

## Using metadata from a project session

Assign the job to a project when creating it or under **Edit Job Details**. In the session's **Edit Session** dialog,
select that same project under **Projects**. A session can belong to several projects.

1. Open the job and check its **Project**.

    ![](shot:steps-cupcake/job-project-assignment)

2. In the metadata table, click **Edit default value** on a column or open a sample cell. Under
   **Project Session Annotations**, choose a value recorded for that column in a session annotation in the same
   project. For example, choose **Homo sapiens** for the organism column.

    ![](shot:steps-cupcake/job-project-suggestions)

3. Check the filled value and click **Save Value**.

    ![](shot:steps-cupcake/job-project-suggestion-saved)

## Adding a note to a job

A job's page shows its information, assigned staff, metadata table, timeline and annotations.

![](shot:steps-cupcake/job-11-detail)

1. Under **User Annotations**, click **Add**. Staff add theirs under **Staff Annotations**.
2. Write the note and click **Save**. You can also add a file, a recording or a calculation.

    ![](shot:steps-cupcake/job-12-note)

The note is listed with the job's annotations.

![](shot:steps-cupcake/job-13-noted)
