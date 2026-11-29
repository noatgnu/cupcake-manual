Title: Storage and reagents
Order: 08
Summary: Storage locations, the reagents in them, their stock and who can use them.
Screens: storage, storage/:id

**Storage Management** shows storage locations as a tree, such as buildings, rooms, freezers, shelves and boxes, and
the reagents kept in each. You can use the locations you created, and those shared with your lab groups.

![](shot:steps-cupcake/storage-01-root)

## Organising locations

1. At the top level, choose **Add Storage**. Give the location's name, description and type.

    ![](shot:steps-cupcake/storage-02-new)

2. Open the location by clicking its name.

    ![](shot:steps-cupcake/storage-03-opened)

3. **Add child storage** (the **+** beside **Storage Locations**) adds a location inside the one that is open.

    ![](shot:steps-cupcake/storage-04-child)

    ![](shot:steps-cupcake/storage-05-nested)

4. **Manage Access** chooses the lab groups whose members can use the location and everything inside it.

    ![](shot:steps-cupcake/storage-06-access)

5. **Edit** changes the location's name and description.

    ![](shot:steps-cupcake/storage-07-edit)

6. **Delete** removes the open location, after asking for confirmation, and shows the location it was in.

    ![](shot:steps-cupcake/storage-08-delete)

    ![](shot:steps-cupcake/storage-09-deleted)

## Keeping a reagent

1. Open a location and choose **Add Reagent**.

    ![](shot:steps-cupcake/reagent-01-location)

2. Type the reagent's name, choosing an existing reagent or giving a new one, and its quantity and unit. Optionally
   give its molecular weight, barcode, notes, expiry date and an image. **Notify on low stock** sends a notification
   when the stock falls below the **Low Stock Threshold**. **Shareable** and **Allow Everyone to Access** share it
   beyond you.

    ![](shot:steps-cupcake/reagent-02-new)

3. Choose **Add Reagent**. The reagent is listed in the location with its stock.

    ![](shot:steps-cupcake/reagent-03-added)

## Its stock

- **Add Quantity** records what is added, such as a new vial.

    ![](shot:steps-cupcake/reagent-04-add)

- **Reserve Quantity** records what is taken for an experiment. A reagent can also be booked from a session step;
  see [Sessions]({filename}sessions.md).

    ![](shot:steps-cupcake/reagent-05-reserve)

- **Usage Journal** lists every quantity added and reserved, newest first, with who did it and their notes.

    ![](shot:steps-cupcake/reagent-07-journal)

The stock is the starting quantity plus what was added, minus what was reserved.

## Its other actions

- **Documents** keeps its safety data sheets, certificates and manuals, in folders of those names.
- **Manage Metadata** describes it with SDRF fields.
- **Manage Access** shares it with lab groups, single users or everyone.
- **Copy Share Link** copies a link that opens it.
- **Edit** changes its notes, expiry date, molecular weight, low stock warning and access.

## Finding reagents

In a location, **Search reagents** finds its reagents by name; **Nested** includes the locations inside it, and
**MW** limits the search to a range of molecular weights. **Scan Barcode** finds a reagent with the camera.

![](shot:steps-cupcake/reagent-06-search)
