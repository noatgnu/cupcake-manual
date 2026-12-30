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

3. **Notes & Files** on a maintenance entry opens its notes and attachments. Type a note and tap **Add Note**, or tap
   the paperclip to attach a file such as a service report. **Open** shows an attached file, and the bin deletes a
   note or file.

    ![](shot:steps-android/instrument-maintenance-files-01)

## Support information and contacts

**Support** on an instrument lists its vendor, manufacturer, serial number, service interval, location, and warranty.
A warranty ending within 60 days is marked **ending soon**, and one that has ended is marked **expired**. Under each
entry are the vendor and manufacturer contacts. Tap an email address or phone number to write or call.

Site staff can tap **Add Support Information…**, edit or delete an entry, and use **Add Vendor Contact** or **Add
Manufacturer Contact** to add a person or desk with an email address and phone number.

![](shot:steps-android/instrument-support-01)

## Instrument files

The folder icon in the instrument's top bar opens its documents, sorted into **Manuals**, **Certificates**, and
**Maintenance**. Pick a folder to see its files, and tap **Open** to view or download one.

If you own or manage the instrument, type an optional description and tap **Upload to Manuals** (or whichever folder you
picked) to add a document. The bin deletes a file after you confirm. Only site staff can upload to **Maintenance**.

![](shot:steps-android/instrument-files-01)

## Instrument access

If you own or manage an instrument, the person icon in its top bar opens **Instrument Access**. Search for a user and
tap **Grant** to let them view and book it. Tick **Manage** to let them manage it too, or untick **Book** to let them
only view it. **Remove** takes their access away. Staff and the owner always have access.

![](shot:steps-android/instrument-access-01)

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
