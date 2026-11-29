Title: Instruments
Order: 07
Summary: Setting up instruments, booking them, logging their maintenance, and who may do what.
Screens: instruments, instruments/:id

**Instruments** lists the instruments you can see; selecting one shows its details on tabs: **Overview**, **Support
Information** (for staff), **Maintenance Logs** (for those who manage it) and **Bookings**.

![](shot:steps-cupcake/instrument-01-list)

## Setting up an instrument

Staff create instruments.

1. Choose **New Instrument**. Give its name and description, and an image if you like. **Accepts Bookings** lets it be
   booked, and **Allow Overlapping Bookings** lets bookings overlap. **Max Days Ahead** and **Max Days Within Usage**
   set which bookings are approved straight away; see [Booking an instrument](#booking-an-instrument).

    ![](shot:steps-cupcake/instrument-02-new)

2. Choose **Create**. The instrument's overview opens.

    ![](shot:steps-cupcake/instrument-03-created)

3. **Add Support Information** records its serial number, vendor, manufacturer, location, how often it is maintained,
   and its warranty. Cupcake notifies before maintenance is due and before the warranty ends.

    ![](shot:steps-cupcake/instrument-04-support)

    ![](shot:steps-cupcake/instrument-05-support-shown)

4. **Manage Permissions** gives users one of three levels: **View** to see the instrument, **Book** to also book it,
   and **Manage** to also change its settings, maintenance logs and permissions.

    ![](shot:steps-cupcake/instrument-06-permissions)

## Describing it with metadata

**Manage Metadata** describes the instrument with SDRF fields, such as `comment[instrument]`, chosen from the official
fields or column templates, or typed. These values are used in the metadata of the jobs run on it.

![](shot:steps-cupcake/instrument-07-metadata)

![](shot:steps-cupcake/instrument-08-metadata-added)

## Booking an instrument

1. Open the instrument's **Bookings** tab and choose **New Booking**.

    ![](shot:steps-cupcake/booking-01-tab)

2. Choose the start and end time and describe the booking. **This is a maintenance booking** books it for
   maintenance.

    ![](shot:steps-cupcake/booking-02-new)

3. Choose **Create Booking**. A booking is approved straight away when it starts within the instrument's **Max Days
   Ahead**, lasts no longer than its **Max Days Within Usage**, and overlaps no other booking. Otherwise it waits for
   approval. An instrument that does not allow overlapping bookings refuses a booking that overlaps another.

    ![](shot:steps-cupcake/booking-03-pending)

4. Staff, and those who manage the instrument, approve it with **Approve**, or withdraw an approval with
   **Unapprove**.

    ![](shot:steps-cupcake/booking-04-to-approve)

    ![](shot:steps-cupcake/booking-05-approved)

A booking can also be made from a session step; see [Sessions]({filename}sessions.md).

## Logging maintenance

1. Open the **Maintenance Logs** tab and choose **Add Log**.

    ![](shot:steps-cupcake/maintenance-01-tab)

2. Give the date, the type (routine, emergency or other), a description and notes. **Save as Template** keeps the
   log to start the next one from.

    ![](shot:steps-cupcake/maintenance-02-new)

3. Choose **Create**. Click a log to show its description and notes.

    ![](shot:steps-cupcake/maintenance-03-logged)

4. **Edit** changes a log, such as its status once the work is done.

    ![](shot:steps-cupcake/maintenance-04-completed)

5. The next new log offers the saved templates; choosing one fills the log in.

    ![](shot:steps-cupcake/maintenance-05-templates)

    ![](shot:steps-cupcake/maintenance-06-from-template)

## Documents and contacts

**Manage Documents** keeps the instrument's manuals, certificates and maintenance documents, in folders of those
names; only staff add to Maintenance.

1. Open the folder, choose **Upload New Document**, pick the file and describe it.

    ![](shot:steps-cupcake/document-01-upload)

2. Choose **Upload**. The document is listed in its folder, to download or delete.

    ![](shot:steps-cupcake/document-02-listed)

**Manage Contacts**, on the support information, keeps the people to contact about it.

## Disabling and deleting

**Toggle Enabled** disables an instrument: only staff can then see or book it.

![](shot:steps-cupcake/instrument-09-disabled)

**Delete Instrument** removes it, after asking for confirmation.

![](shot:steps-cupcake/instrument-10-delete)
