Title: Protocols
Order: 02
Summary: Writing protocols with sections and steps, sharing them, and starting sessions from them.

The **Protocols** tab lists your protocols, those shared with you, and public ones. Search narrows the list by title
or description.

![](shot:gui-android/protocols-list)

## Example protocol

**Expression and purification of Rab10 (1-181)** is the example used here. In the **Overnight culture** section, the first step links **LB broth medium** as a reagent. Its templates show the quantity, unit, and name in the step.

![](shot:steps-android/rab10-protocol-section)

## Creating a protocol

1. The add button (`+`) opens **New Protocol** with a title, an optional description, and a **Public** toggle.

    ![](shot:steps-android/protocol-01-create)

    ![](shot:steps-android/protocol-02-filled)

2. **Create** saves the protocol and opens its detail screen.

    ![](shot:steps-android/protocol-03-detail)

3. Tap `+` in the top bar to add a section to the protocol.

    ![](shot:steps-android/protocol-04-add-section)

    Once saved, the section appears under the protocol description.

    ![](shot:steps-android/protocol-05-section-added)

4. Select the section to open it, then tap **Add Step** at the bottom. Enter the step description and an optional
   duration using the **d**, **h**, **m** and **s** boxes. Values roll over, so 90 minutes is saved as 1h 30m.

    ![](shot:steps-android/protocol-06-add-step)

    ![](shot:steps-android/protocol-07-step-filled)

    **Add** saves the step with its duration shown underneath.

    ![](shot:steps-android/protocol-08-step-added)

## Inserting dynamic reagent values in step descriptions

A step's description can contain tokens that resolve to an attached reagent's real values instead of
always repeating a fixed quantity, so the same protocol stays accurate when it's reused with different
reagent amounts. Once a reagent is attached to a step (its overflow menu's **Attach reagent**), opening
**Edit step** shows an **Insert Reagent** button next to the description field.

![](shot:steps-android/protocol-13-insert-reagent-button)

Tapping it lists each attached reagent with a button per property: **Name**, **Quantity**, **Unit**, and
**Scaled Quantity** when the reagent is scalable. Picking one inserts the matching token
(`%id.quantity%`, for example) at the cursor.

![](shot:steps-android/protocol-14-reagent-token-picker)

A description can mix literal text with as many tokens as needed.

![](shot:steps-android/protocol-15-tokens-filled)

Saved steps show the resolved values highlighted in place of the raw tokens, so the real quantity and
unit are what everyone sees when running the protocol.

![](shot:steps-android/protocol-16-tokens-rendered)

## Importing a protocol

The cloud download button in the **Protocols** toolbar imports an existing protocol either **From a Link** or by
browsing your connected **protocols.io** account.

![](shot:steps-android/protocol-12-import)

## Rating, sharing and managing a protocol

The overflow menu (⋮) on a protocol's detail screen holds **Export as HTML**, **Rate protocol**, **Manage access**,
**Export to protocols.io**, and **Delete protocol**.

![](shot:steps-android/protocol-09-overflow)

- **Export as HTML** gets a link to a printable HTML copy of the protocol and opens the share sheet, so you can open
  it in a browser, save it, or send it. The link stops working after a short time, 10 minutes unless your site
  changed it.
- **Rate protocol** scores the protocol's complexity and duration accuracy from 0 to 10.

    ![](shot:steps-android/protocol-10-rate)

- **Manage access** lists the owner, editors, and viewers. Use search to find users to add.

    ![](shot:steps-android/protocol-11-access)

## From a protocol

Starting a session from a protocol begins a run of it; see [Sessions]({filename}sessions.md).
