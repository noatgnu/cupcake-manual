Title: Protocols
Order: 02
Summary: Writing protocols with sections and steps, sharing them, and starting sessions from them.

**Protocols** lists your protocols, those shared with you, and public ones in the sidebar. Search narrows the list by
title or description.

![](shot:gui-macos/protocols-list)

## Example protocol

**Expression and purification of Rab10 (1-181)** is the example used here. In the **Overnight culture** section, the first step links **LB broth medium** as a reagent. Its templates show the quantity, unit, and name in the step.

![](shot:steps-macos/rab10-protocol-section)

![](shot:steps-macos/rab10-protocol-step)

## Creating a protocol

1. Click `+` in the toolbar (or choose **File > New Protocol...**) to open **New Protocol** with a title, an optional
   description, and a **Public** toggle. **Import** brings an existing protocol in from a link or from your connected
   protocols.io account; see [Getting started]({filename}getting-started.md).

    ![](shot:steps-macos/protocol-01-create)

    ![](shot:steps-macos/protocol-02-filled)

2. **Create** saves the protocol in the sidebar. Selecting it opens its sections and steps in the detail panes, where
   **Add Section** in the toolbar builds it out into sections and steps.

    ![](shot:steps-macos/protocol-03-detail)

3. Click **Add Section** to add a section, then click **Edit Section** at the bottom of the step pane to give it a
   descriptive title.

    ![](shot:steps-macos/protocol-04-add-section)

    ![](shot:steps-macos/protocol-05-section-added)

4. Click **Add Step** to open **New Step**, enter the step text (with rich-text formatting and reagent tokens), and
   optionally set a **Duration** using the days, hours, minutes and seconds boxes. Values roll over, so 90 minutes is
   saved as 1h 30m.

    ![](shot:steps-macos/protocol-06-add-step)

    **Save** adds the step to the section with its duration shown underneath.

    ![](shot:steps-macos/protocol-07-step-added)

## Inserting dynamic reagent values in step descriptions

Once a reagent is attached to a step (its **Attach Reagent** action), opening **Edit Step** shows an eyedropper
button next to the rich-text toolbar.

![](shot:steps-macos/protocol-13-insert-reagent-button)

Clicking it lists each attached reagent with a button per property: **Name**, **Quantity**, **Unit**, and **Scaled
Quantity** when the reagent is scalable. Picking one inserts the matching token (`%id.quantity%`, for example) at
the cursor.

![](shot:steps-macos/protocol-14-reagent-token-picker)

A description can mix literal text with as many tokens as needed.

![](shot:steps-macos/protocol-15-tokens-filled)

Saved steps show the resolved values highlighted in place of the raw tokens, so the real quantity and unit are
what everyone sees when running the protocol.

![](shot:steps-macos/protocol-16-tokens-rendered)

## Rating, sharing and managing a protocol

The detail toolbar holds **Rate Protocol**, **Manage Access**, **Open in New Window**, **Export as HTML**, **Export to
protocols.io**, and **Delete Protocol**.

- **Rate Protocol** scores the protocol's complexity and duration accuracy from 0 to 10.

    ![](shot:steps-macos/protocol-08-rate)

- **Manage Access** lists the owner, editors, and viewers, and lets you search for users to add.

    ![](shot:steps-macos/protocol-09-access)

## From a protocol

**New Session** in the toolbar starts a session from the protocol; see [Sessions]({filename}sessions.md). **Export to
protocols.io** copies it to your protocols.io account.
