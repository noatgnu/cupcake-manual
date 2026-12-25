Title: Protocols
Order: 02
Summary: Writing protocols with sections and steps, sharing them, and starting sessions from them.

**Protocols** lists your protocols, those shared with you, and public ones. Search narrows the list by title or
description.

![](shot:gui-ios/protocols-list)

## Example protocol

**Expression and purification of Rab10 (1-181)** is the example used here. In the **Overnight culture** section, the first step links **LB broth medium** as a reagent. Its templates show the quantity, unit, and name in the step.

![](shot:steps-ios/rab10-protocol-section)

![](shot:steps-ios/rab10-protocol-step)

![](shot:gui-ipados/rab10-protocol-step)

## Creating a protocol

1. Tap the add button (`+`) in the toolbar to open **New Protocol** with a title, an optional description, and a
   visibility toggle. **Import** brings an existing protocol in from a link or from your connected protocols.io account;
   see [Getting started]({filename}getting-started.md).

    ![](shot:steps-ios/protocol-01-create)

    ![](shot:steps-ios/protocol-02-filled)

2. **Create** saves the protocol in your list. Select it to open its detail view, where **Add Section** builds it out
   into sections and steps.

    ![](shot:steps-ios/protocol-03-detail)

3. Tap **Add Section** to create a section and open it. Tap **Edit Section** to give it a descriptive title.

    ![](shot:steps-ios/protocol-04-add-section)

    ![](shot:steps-ios/protocol-05-section-added)

4. Tap **Add Step** at the bottom of the section to enter the step text (with rich-text formatting and reagent tokens)
   and an optional **Duration** using the days, hours, minutes and seconds boxes. Values roll over, so 90 minutes is
   saved as 1h 30m.

    ![](shot:steps-ios/protocol-06-add-step)

    **Save** adds the step to the section with its duration shown underneath.

    ![](shot:steps-ios/protocol-07-step-added)

## Inserting dynamic reagent values in step descriptions

Once a reagent is attached to a step (its **Attach Reagent** action), opening **Edit Step** shows an eyedropper
button next to the rich-text toolbar.

![](shot:steps-ios/protocol-13-insert-reagent-button)

Tapping it lists each attached reagent with a button per property: **Name**, **Quantity**, **Unit**, and **Scaled
Quantity** when the reagent is scalable. Picking one inserts the matching token (`%id.quantity%`, for example) at
the cursor.

![](shot:steps-ios/protocol-14-reagent-token-picker)

A description can mix literal text with as many tokens as needed.

![](shot:steps-ios/protocol-15-tokens-filled)

Saved steps show the resolved values highlighted in place of the raw tokens, so the real quantity and unit are
what everyone sees when running the protocol.

![](shot:steps-ios/protocol-16-tokens-rendered)

## Rating, sharing and managing a protocol

The overflow menu (`...`) on a protocol's detail screen holds **Rate Protocol**, **Manage Access**, **Export to
protocols.io**, and **Delete Protocol**.

- **Rate Protocol** scores the protocol's complexity and duration accuracy from 0 to 10.

    ![](shot:steps-ios/protocol-08-rate)

- **Manage Access** lists the owner, editors, and viewers, and lets you search for users to add.

    ![](shot:steps-ios/protocol-09-access)

## From a protocol

**New Session** starts a session from the protocol; see [Sessions]({filename}sessions.md). **Export to protocols.io**
copies it to your protocols.io account.
