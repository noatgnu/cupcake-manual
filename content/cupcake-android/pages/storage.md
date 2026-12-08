Title: Storage and reagents
Order: 05
Summary: Storage locations, the reagents in them, their stock, barcode scanning, and who can use them.

The **Storage** tab shows your lab's storage locations as a hierarchy, such as buildings, rooms, freezers, shelves and
boxes, searchable by name.

![](shot:gui-android/storage-list)

## Creating storage locations

1. Tap the new location button in the top bar to open **New Location**, then enter a name, choose a location type
   (such as **Freezer**, **Fridge**, **Shelf**, or **Box**), and add an optional description.

    ![](shot:steps-android/storage-01-create-location)

    ![](shot:steps-android/storage-02-location-filled)

2. **Create** saves the location. Select a location to open it, add nested sub-locations with the folder button, or
   edit the location's details.

    ![](shot:steps-android/storage-03-location-detail)

## Adding a reagent

1. Inside a storage location, tap the flask button in the top bar to open **Add Reagent**.

    ![](shot:steps-android/storage-04-add-reagent)

2. Enter the reagent name, unit, quantity, and any optional details such as molecular weight, barcode, expiration date,
   or a low stock threshold.

    ![](shot:steps-android/storage-05-reagent-filled)

3. **Add** stores the reagent in that location alongside any sub-locations.

    ![](shot:steps-android/storage-06-location-populated)

## Tracking stock changes

1. Selecting a stored reagent opens its detail view with its starting quantity, current quantity, action history, and
   metadata fields.

    ![](shot:steps-android/storage-07-reagent-detail)

2. Tap **Record Action** to log stock added (**Add**) or used (**Reserve**), with a quantity and note.

    ![](shot:steps-android/storage-08-record-action)

3. **Save** appends the entry to **History** and updates **Current Quantity**.

    ![](shot:steps-android/storage-09-reagent-updated)

## Finding reagents by barcode and Scan Stand

Tap the scan button in the top bar to choose **Scan Single Barcode** or **Continuous Scan Stand**, reading 1D barcodes,
QR codes, and DataMatrix labels with the camera (using bundled on-device ML Kit). A recognized code opens the matching
reagent, storage location, or instrument directly; an unmatched barcode filters the list and offers **Add Reagent**
(pre-filling the barcode) or **Bind Existing** to attach the barcode to an existing stored reagent offline.

![](shot:steps-android/storage-10-scan-barcode)

## Printing and exporting QR labels

Open a stored reagent or storage location and tap the top-right overflow menu (`⋮`), or tap the QR button in an
instrument's top bar, then choose **Print / Export QR Label** to generate a printable US Letter PDF sheet on-device:

- **QR Payload Format**: Choose **Web Share URL** (opens in web browsers and native Cupcake apps) or **Compact Offline
  URI** (`cupcake://reagent/...`, `cupcake://storage/...`, or `cupcake://instrument/...` for small cryovial labels and
  offline-only scanning).
- **Labels on Sheet**: Print 1, 2, 4, or 8 copies per page with dashed cut lines, then tap **Share PDF** or **Print**.

![](shot:steps-android/storage-17-qr-label)

## Passive NFC tags

On Android devices with NFC enabled, you can read and write passive NDEF URI tags (including pre-formatted `Ndef` and
blank `NdefFormatable` NTAG213/215/216 stickers) without batteries:

- **Writing a tag**: Open a stored reagent or storage location and tap the top-right overflow menu (`⋮`), or tap the NFC
  icon on an instrument, and choose **Write NFC Tag**. Pick **Web Share URL** (works in browsers and native apps) or **Compact
  Offline URI** (`cupcake://reagent/...`, `cupcake://storage/...`, or `cupcake://instrument/...` for smaller 144-byte
  NTAG213 tags), tap **Ready to Write NFC Tag**, and hold the tag against the back of your device. Backgrounding the app
  automatically cancels any pending write so an unrelated tag cannot be overwritten unintentionally.
- **Tapping to open**: Hold any bound Cupcake tag against your device while browsing the app (foreground dispatch) or
  from the home screen (`NDEF_DISCOVERED`) to open the matching stored reagent, storage location, or instrument
  directly. NFC actions are hidden automatically on devices without NFC hardware.

## Managing access

Inside a storage location, open the top-right overflow menu (`⋮`) and choose **Manage Access** to pick the lab groups
whose members can use it and everything inside it (you can also choose **Edit Location** or **Copy Share Link** from the
same menu).

![](shot:steps-android/storage-11-location-access)

A stored reagent has its own **Manage Access**, reached from the lock button in its detail top bar, with **Shareable**
and **Allow Everyone** toggles plus a choice of lab groups and specific users.

![](shot:steps-android/storage-12-reagent-access)

**Copy Share Link**, in the top-right overflow menu (`⋮`) on a location or stored reagent, copies a link that opens it
directly for anyone it is shared with.

## Editing or deleting a reagent

The pencil button on a stored reagent's detail screen opens **Edit**, changing its storage location, molecular
weight, barcode (including scanning a new one), expiration date, low stock threshold, notes, and sharing.
**Delete Stored Reagent** removes it along with its action history, after confirming.

![](shot:steps-android/storage-13-reagent-edit)

## Reagent metadata

A stored reagent has its own metadata table for SDRF fields, added and searched from column templates the same way
as instruments.

1. Tap **Add Metadata Field**, switch to **From Template**, and search for the SDRF column (for example, `reduction
   reagent` to pick `comment[reduction reagent]` and choose the `ms-proteomics` schema).

    ![](shot:steps-android/storage-14-reagent-metadata-search)

2. Tap the newly added row and start typing (for example, `DTT`). Matching ontology terms appear under
   **Suggestions** with their accession numbers.

    ![](shot:steps-android/storage-15-reagent-metadata-autocomplete)

3. Tap the matching term (**Dithiothreitol (DTT)**) to fill in the validated SDRF value
   (`NT=Dithiothreitol (DTT);AC=PRIDE:0000608`), then **Save**.

    ![](shot:steps-android/storage-16-reagent-metadata-filled)
