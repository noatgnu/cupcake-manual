Title: Instruments
Order: 06
Summary: Booking instruments, logging their maintenance, and attaching SDRF metadata.

**Instruments**, under **More**, lists the instruments available for booking, searchable by name. Each entry shows
whether the instrument is enabled and accepting bookings.

![](shot:gui-android/instruments-list)

## Viewing an instrument

Selecting an instrument opens its detail screen with its description, availability status, existing **Bookings**,
**Maintenance** logs, and **Metadata** fields. The pencil button in the top bar edits the instrument's details.

![](shot:steps-android/instrument-01-detail)

## Booking an instrument

1. Tap **Book** under **Bookings** to open **Book Instrument**. Set the start time (and optionally an end time),
   enter a description, and mark whether the booking is for maintenance.

    ![](shot:steps-android/instrument-02-book-dialog)

    ![](shot:steps-android/instrument-03-book-filled)

2. **Save** adds the booking under **Bookings** with its time range and approval status.

    ![](shot:steps-android/instrument-04-booked)

## Logging maintenance

1. Tap **Log Maintenance** under **Maintenance** to open **Log Maintenance**. Choose the date, maintenance **Type**
   (such as **Routine**), **Status** (such as **Pending**, **In progress**, or **Completed**), description, and notes.

    ![](shot:steps-android/instrument-05-maintenance-dialog)

    ![](shot:steps-android/instrument-06-maintenance-filled)

2. **Save** records the entry under **Maintenance** with its timestamp and status.

    ![](shot:steps-android/instrument-07-maintenance-logged)

## Adding SDRF metadata

Each instrument has its own metadata table for standard SDRF specifications (such as its PSI-MS instrument ontology
term), which can be carried into instrument jobs that use the machine.

1. Tap **Add Metadata Field** under **Metadata**, switch to **From Template**, and search for the SDRF column (for
   example, `instrument` to choose `comment[instrument]` from the `ms-proteomics` schema).

    ![](shot:steps-android/instrument-08-add-metadata)

2. Start typing the machine name in **Value** (for example, `Velos`). Matching PSI-MS ontology terms appear under
   **Suggestions** with their accession numbers and definitions.

    ![](shot:steps-android/instrument-09-metadata-autocomplete)

3. Select the matching term (**LTQ Orbitrap Velos**) to fill in the validated SDRF value
   (`NT=LTQ Orbitrap Velos;AC=MS:1001742`).

    ![](shot:steps-android/instrument-10-metadata-filled)

4. **Add** saves the field under **Metadata**, where tapping it edits the value with the same ontology autocomplete
   and its menu (⋮) provides **Find & Replace** and **Delete**.

    ![](shot:steps-android/instrument-11-metadata-added)
