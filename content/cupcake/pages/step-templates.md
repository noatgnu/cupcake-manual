Title: Reagent templates in steps
Order: 03a
Summary: Writing a step's reagent names, quantities and units into its text with templates.

A step's text can name the reagents of the step through templates, which are filled in with the reagent's name,
quantity or unit wherever the step is shown. Changing the reagent changes the text with it.

## The syntax

A template is `%ID.property%`, where `ID` is the id of the reagent on the step: the step reagent, not the reagent in
storage. The same reagent added to two steps has a different id on each.

| Template | Becomes |
|---|---|
| `%ID.name%` | the reagent's name |
| `%ID.quantity%` | the quantity the step uses |
| `%ID.scaled_quantity%` | the quantity multiplied by the scaling factor, for a scalable reagent; otherwise the quantity |
| `%ID.unit%` | the reagent's unit |

For example, with LB broth medium added to a step as reagent 12, 300 mL, the text

    Transfer the selected colony into %12.quantity% %12.unit% %12.name%.

shows as "Transfer the selected colony into 300 mL LB broth medium."

## Using templates

1. In the protocol editor, select the step and choose **Add Reagent**: the reagent's name, unit and quantity, and
   whether it is **scalable**, with its scaling factor.

    ![](shot:steps-cupcake/template-01-reagent)

2. Beside the reagent, **Insert Template** shows its templates with its id, and copies one to paste into the text.

    ![](shot:steps-cupcake/template-02-insert-menu)

3. Edit the step with **Edit Step**. While you write, type a space and `%` to see the step's reagents and their
   templates; keep typing part of a reagent's name or id to narrow the list, and click a template to insert it.

    ![](shot:steps-cupcake/template-03-suggest)

4. **Step Reagents**, below the text, lists the step's reagents with their ids, and buttons that insert their quantity,
   unit, name and scaled quantity at the cursor. **Template Help** explains the syntax.

    ![](shot:steps-cupcake/template-04-written)

5. **Preview** shows the text with the templates filled in. Save the step.

    ![](shot:steps-cupcake/template-05-preview)

A new step has no reagents yet, so write its templates afterwards: create the step, add its reagents, then edit its
text.

## Where templates are filled in

- In the protocol editor and in sessions, where each filled-in value is highlighted and names its reagent when the
  pointer rests on it.

    ![](shot:steps-cupcake/template-06-filled)

    ![](shot:steps-cupcake/template-07-session)

- In a session exported as HTML.
- On protocols.io, when a protocol or session is exported: a quantity followed by the unit of the same reagent
  becomes a protocols.io amount, and the export's scaling factor multiplies the scaled quantities again.

A template naming a reagent that is not on the step is shown as written, and the protocols.io export lists it among
its warnings.
