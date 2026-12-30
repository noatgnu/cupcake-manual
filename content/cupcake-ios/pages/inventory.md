Title: Storage and instruments
Order: 05
Summary: Managing storage locations and reagents, booking instruments, logging maintenance, and attaching SDRF metadata.

**Inventory** covers your lab's storage locations and the reagents kept in them, and the instruments available for
booking. Use the segmented control at the top to switch between **Storage** and **Instruments**.

![](shot:gui-ios/inventory-storage)

## Storage

Storage locations are organised as a hierarchy, such as buildings, rooms, freezers, shelves and boxes.

1. Tap `+` in the toolbar and choose **New Location**, then enter a name, select a **Type** (such as **Freezer**,
   **Fridge**, **Shelf**, or **Box**), and add an optional description.

    ![](shot:steps-ios/storage-01-create-location)

2. Selecting a location opens its sub-locations and stored reagents. Inside a location, tap `+` and choose **Add
   Reagent** to enter the reagent name, unit, quantity, and any optional details such as barcode, expiration date, or a
   low stock threshold.

    ![](shot:steps-ios/storage-02-add-reagent)

3. **Save** stores the reagent in that location alongside any sub-locations.

    ![](shot:steps-ios/storage-03-location-detail)

4. Selecting a stored reagent opens its detail screen with **Stock**, **History**, **Metadata**, **Documents**, and
   **Notifications**. Tap `+` in the toolbar to record stock added (**Add**) or used (**Reserve**); saving appends the
   entry to **History** and updates **Current Quantity**.

    ![](shot:steps-ios/storage-04-reagent-detail)

### Finding reagents by barcode and Scan Stand

Tap the barcode button in a location's toolbar to choose **Scan Single Barcode** or **Continuous Scan Stand**. The
scanner reads 1D barcodes, QR codes, and DataMatrix labels: a recognized reagent, storage location, or instrument link
opens it directly, while an unmatched barcode offers one-tap registration of a new stored reagent (with the barcode
pre-filled) or **Bind to Existing Reagent** to attach the barcode to an existing item offline.

### Printing and exporting QR labels

From the overflow menu (`...`) on a stored reagent, storage location, or instrument, choose **Print / Export QR Label**
to generate a printable US Letter PDF sheet on-device:

- **QR Payload Format**: Choose **Web Share URL** (opens in both web browsers and native Cupcake apps) or **Compact
  Offline URI** (`cupcake://reagent/...`, `cupcake://storage/...`, or `cupcake://instrument/...` for small cryovial
  labels and offline-only scanning).
- **Labels on Sheet**: Print 1, 2, 4, or 8 copies per page with dashed cut lines, then tap **Share / Save PDF** or
  **Print**.

![](shot:steps-ios/storage-11-qr-label)

### Passive NFC tags

On NFC-capable iPhones, you can bind passive NDEF URI tags (such as NTAG213, NTAG215, or NTAG216 stickers on bottles,
freezers, or instrument benches) without batteries or pairing:

- **Writing a tag**: Open the overflow menu (`...`) on a stored reagent, storage location, or instrument and tap
  **Write NFC Tag**. Choose **Web Share URL** (opens in web browsers and Cupcake) or **Compact Offline URI**
  (`cupcake://reagent/...`, `cupcake://storage/...`, or `cupcake://instrument/...` for smaller tags like 144-byte
  NTAG213), check the estimated NDEF byte size, tap **Write to NFC Tag**, and hold the top of your iPhone against the
  tag.
- **Tapping to open**: Tap **Scan NFC Tag** from the storage scan menu, or tap a Web Share URL tag while on the home
  screen (background NFC reading), to jump straight to the matching reagent, storage location, or instrument. NFC
  options are hidden automatically on devices without NFC hardware.

### Managing access

In a location's overflow menu (`...`), **Manage Access** chooses the lab groups whose members can use it and
everything inside it.

![](shot:steps-ios/storage-05-location-access)

A stored reagent has its own **Manage Access**, reached from its `...` menu, with **Shareable** and **Allow everyone
to access** toggles plus a choice of lab groups and specific users.

![](shot:steps-ios/storage-06-reagent-access)

**Copy Share Link**, next to it, copies a link to the location or reagent that opens it directly for anyone it is
shared with.

### Editing or deleting a reagent

**Edit Reagent**, in the same `...` menu, changes its storage location, molecular weight, barcode, expiration,
low stock threshold, notes, and sharing, or deletes it.

![](shot:steps-ios/storage-07-reagent-edit)

### Reagent metadata

A stored reagent has its own metadata table for SDRF fields, added and searched from column templates the same way
as instruments.

1. Tap **Add Metadata Field** under **Metadata**, then search for the SDRF column template (for example, `reduction
   reagent` to pick `comment[reduction reagent]` and choose the `ms-proteomics` schema).

    ![](shot:steps-ios/storage-08-reagent-metadata-search)

2. Tap the newly added row to open **Edit Value**, and start typing (for example, `DTT`). Matching ontology terms
   appear under **Suggestions** with their accession numbers.

    ![](shot:steps-ios/storage-09-reagent-metadata-autocomplete)

3. Tap the matching term (**Dithiothreitol (DTT)**) to fill in the validated SDRF value
   (`NT=Dithiothreitol (DTT);AC=PRIDE:0000608`), then **Save**.

    ![](shot:steps-ios/storage-10-reagent-metadata-filled)

## Instruments

Switching to **Instruments** lists the instruments available for booking, searchable by name. Each entry shows whether
the instrument is enabled and accepting bookings.

![](shot:gui-ios/inventory-instruments)

Selecting an instrument opens its detail view with **Info**, **Bookings**, **Metadata**, and **Maintenance**. The
toolbar provides shortcuts to book the instrument, log maintenance, or open the overflow menu (`...`) to edit, enable
or disable, or delete it.

![](shot:steps-ios/instrument-01-detail)

### Booking an instrument

Tap the calendar button in the toolbar to open **Book Instrument**, set the start time (and optional end time), enter a
description, and mark whether the booking is for maintenance. **Save** records the booking under **Bookings**.

![](shot:steps-ios/instrument-02-book)

### Logging maintenance

Tap the wrench button in the toolbar to open **Log Maintenance**, choose the date, type, and status, and enter a
description and notes. **Save** records the entry under **Maintenance**.

![](shot:steps-ios/instrument-03-maintenance)

**Notes & Files** under a maintenance entry opens its notes and attachments. Type a note and tap **Add Note**, or
tap **Attach File…** to attach a file such as a service report. **Open** shows an attached file, and the bin deletes
a note or file.

![](shot:steps-ios/instrument-maintenance-files-01)

### Adding SDRF metadata

Each instrument has its own metadata table for standard SDRF specifications (such as its PSI-MS instrument ontology
term), which can be carried into instrument jobs that use the machine.

1. Tap **Add Metadata Field** under **Metadata** to open **Add Column**, then search for the SDRF column template (for
   example, `instrument` to pick `comment[instrument]` and choose the `ms-proteomics` schema).

    ![](shot:steps-ios/instrument-04-add-metadata)

2. Tap the newly added `comment[instrument]` row to open **Edit Value**, and start typing the machine name (for example,
   `Velos`). Matching PSI-MS ontology terms appear under **Suggestions** with their accession numbers and definitions.

    ![](shot:steps-ios/instrument-05-metadata-autocomplete)

3. Tap the matching term (**LTQ Orbitrap Velos**) to fill in the validated SDRF value
   (`NT=LTQ Orbitrap Velos;AC=MS:1001742`).

    ![](shot:steps-ios/instrument-06-metadata-filled)

4. **Save** stores the term under **Metadata** alongside the instrument's bookings and maintenance history.

    ![](shot:steps-ios/instrument-07-metadata-saved)

## Support information and contacts

**Support** on an instrument lists its vendor, manufacturer, serial number, service interval, location, and warranty.
A warranty ending within 60 days is marked **ending soon**, and one that has ended is marked **expired**. Under each
entry are the vendor and manufacturer contacts. Tap an email address or phone number to write or call.

Site staff can tap **Add Support Information…**, swipe left on an entry or touch and hold it to **Edit** or **Delete** it, and use **Add Vendor
Contact** or **Add Manufacturer Contact** to add a person or desk with an email address and phone number.

![](shot:steps-ios/instrument-support-01)

## Instrument files

**Files…** in the instrument's **More** menu opens its documents, sorted into **Manuals**, **Certificates**, and
**Maintenance**. Pick a folder to see its files, and tap **Open** to view or download one.

If you own or manage the instrument, type an optional description and tap **Upload to Manuals…** (or whichever folder
you picked) to add a document. The bin deletes a file after you confirm. Only site staff can upload to **Maintenance**.

![](shot:steps-ios/instrument-files-01)

## Instrument access

If you own or manage an instrument, **Manage Access…** in its overflow menu (`...`) opens **Instrument Access**. Search
for a user and tap **Grant** to let them view and book it. Turn on **Manage** to let them manage it too, or turn off
**Book** to let them only view it. **Remove** takes their access away. Staff and the owner always have access.

![](shot:steps-ios/instrument-access-01)

## Notifications

The server sends alerts about the things in **Inventory**: maintenance that is due or completed on an instrument,
approved bookings, and reagents that are running low, have expired or are about to expire. The bell in the tab bar
shows how many alerts you haven't read. Tap it to open the list. On iPad it opens in its own window.

![](shot:steps-ios/notifications-01-inbox)

Unread alerts are in bold with a dot. Choose **All** or **Unread** to filter the list. Tapping an alert marks it as
read, and if it is about an instrument or a reagent, Cupcake opens that item.

![](shot:steps-ios/notifications-02-opened)

To mark an alert as read without opening it, swipe left on it and tap **Read**. **Mark All Read** marks the whole list
as read. The list shows only alerts from the server: messages other people send you aren't shown, and **Mark All Read**
leaves them unread. Notifications need a connection to the server and appear only if your server has them turned on.
