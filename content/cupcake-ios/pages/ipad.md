Title: Using an iPad
Order: 12
Summary: How lists, windows, sessions and Bench Mode use the larger screen of an iPad, and which keyboard shortcuts work there.

On iPad, Cupcake uses the extra width to show a list and the selected item side by side, and it can open protocols,
sessions, jobs and metadata tables in their own windows. Everything works the same way as on iPhone: the layout
changes, the features do not.

## Tab bar and sidebar

The tabs sit in a floating bar at the bottom of the screen. Tap the sidebar button at the top left to hide or show the
list column, which gives the selected item the full width of the screen.

## Two-column lists

Each tab shows its list on the left and the selected item on the right. Until you pick something, the right column
shows a short hint such as **No Protocol Selected**.

### Protocols

Select a protocol to see its sections in the middle column and the steps of the selected section on the right. Tap
another section to switch steps without leaving the protocol.

![](shot:gui-ipados/protocols-sections)

Opening a step shows its text, with reagent templates resolved, and its reagents, while the protocol list stays in
view. The button at the top right opens the step in its own window.

![](shot:gui-ipados/rab10-protocol-step)

### Sessions

Select a session to work through its steps while the session list stays in view. **View Options** opens as a popover
instead of sliding up from the bottom.

![](shot:gui-ipados/sessions-detail)

Notebook View shows the whole session as one page next to the session list. Adding an annotation names the step it
belongs to, so you can see where it will go before you choose a tool.

![](shot:gui-ipados/rab10-notebook)

![](shot:gui-ipados/rab10-notebook-add)

### Jobs

Select a job to see its funding, lab group, staff and metadata summary beside the job list.

![](shot:gui-ipados/jobs-detail)

### Storage and Instruments

In the **Storage** tab, select a location to list its reagents on the right. Locations inside it appear in the left
column, so you can move down the hierarchy without losing the reagent list.

![](shot:gui-ipados/inventory-storage-location)

Switch to **Instruments** to see each instrument's bookings, metadata and maintenance log beside the list.

![](shot:gui-ipados/inventory-instrument-detail)

## Working in several windows

On iPad, Cupcake can keep several things open at once, each in its own window that you can place side by side, in
Split View, or in Stage Manager.

- **Protocols, steps and jobs**: tap the **Open in New Window** button in the toolbar.
- **Sessions**: choose **Open in New Window** from the **Session Actions** menu (`...`). Each step in the session list
  also has its own new-window button, so you can keep one step open while you work on another.
- **Metadata editor**: in a job, tap **Open Editor**. The metadata editor opens full screen in **Grid** layout with a
  frozen sample column, pinned column headers, and spreadsheet tools (range selection, Fill Down, Fill Series, Clear,
  Copy and Paste TSV, Find & Replace, and Undo/Redo). Use the toolbar switcher to toggle between **Grid** and
  **Grouped** layouts, or tap **Open in New Window** to move the editor into its own window for Split View or Stage
  Manager. See [Metadata editor]({filename}jobs.md#metadata-editor).
- **Templates, metadata tables and lab groups**: the buttons in the Jobs toolbar open their managers as separate
  windows instead of sheets.

![](shot:gui-ipados/metadata-editor-grid)

![](shot:gui-ipados/metadata-editor-grouped)

The full table's export menu offers **Export as SDRF**, **Export as Excel**, and **Name Cupcake in the SDRF**.

![](shot:gui-ipados/jobs-metadata-export)

## Bench Mode

On iPad, Bench Mode uses two columns. The left column holds the step instructions, the step checklist and the timer.
The right column shows the current step and the hotkeys that are active. The command field, **Speak**, **OCR**, **Scan
Stand** and the camera stay along the bottom edge.

![](shot:gui-ipados/bench-mode-ipad)

## Keyboards, keypads and foot pedals

With a keyboard attached, hold `⌘` to see the shortcuts for the screen you are on. A session has its own **Session**
menu: see [Keyboard shortcuts on iPad]({filename}sessions.md#keyboard-shortcuts-on-ipad).

In Bench Mode, a keyboard, keypad or foot pedal can move between steps, start voice commands, run the timer and
confirm or cancel changes. The right column lists the keys that are active, including the function keys F13 to F23.
See [Hardware triggers, hotkeys, and shortcuts]({filename}bench-mode.md#hardware-triggers-hotkeys-and-shortcuts).
