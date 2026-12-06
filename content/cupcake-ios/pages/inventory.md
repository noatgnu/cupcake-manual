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
