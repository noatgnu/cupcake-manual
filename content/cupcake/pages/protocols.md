Title: Protocols
Order: 03
Summary: Writing protocols with sections, steps and reagents, and importing them from protocols.io.
Screens: protocols, protocols/:id/edit

**Protocols** lists your protocols, those shared with you and public ones. Selecting one shows its description,
number of steps, ratings of complexity and duration, and where it came from.

![](shot:steps-cupcake/protocol-01-list)

## Example protocol

**Expression and purification of Rab10 (1-181)** is the example used here. In the **Overnight culture** section, the first step links **LB broth medium** as a reagent. Its templates show the quantity, unit, and name in the step.

## Creating a protocol

1. Choose **Create Protocol**, then **Create New** and enter the title and an optional description. **Enable for
   public view** lets others view and use it. **Import from protocols.io** imports a protocol from its protocols.io
   address instead, with its steps, sections and reagents.

    ![](shot:steps-cupcake/protocol-02-new)

2. The editor opens.

    ![](shot:steps-cupcake/protocol-03-editor)

3. Add a section and give it a title and a duration.

    ![](shot:steps-cupcake/protocol-04-section)

4. Select the section and **Add Step**: describe the step and optionally give its duration.

    ![](shot:steps-cupcake/protocol-05-step)

5. **Save Protocol**.

    ![](shot:steps-cupcake/protocol-06-written)

![](shot:gui-cupcake/cupcake-protocol-editor)

## Reagents in steps

A step can list the reagents it needs, with a quantity and unit. A **scalable** reagent's quantity is multiplied by
its scaling factor. The step's text can name its reagents with templates such as `%12.quantity%`; see
[Reagent templates in steps]({filename}step-templates.md).

## Sharing, rating and deleting

Selecting a protocol shows its statistics and ratings.

![](shot:steps-cupcake/protocol-12-selected)

- **Make public** lets everyone view and use the protocol.

    ![](shot:steps-cupcake/protocol-13-public)

- **Your rating** rates how complex it is and how long it takes, from 0 to 10; its averages are shown with it.

    ![](shot:steps-cupcake/protocol-14-rating)

- **All**, **My Protocols**, **Shared** and **Public** filter the list.

    ![](shot:steps-cupcake/protocol-15-public-list)

- **Delete** removes a protocol, after asking for confirmation.

    ![](shot:steps-cupcake/protocol-16-delete)

## From a protocol

**Start Session** starts a session from the protocol; see [Sessions]({filename}sessions.md). **Export to
protocols.io** copies it to protocols.io; see [protocols.io]({filename}protocols-io.md).
