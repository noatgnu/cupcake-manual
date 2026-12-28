Title: Using a tablet
Order: 07
Summary: How navigation, list screens, sessions and Bench Mode adapt to a tablet's larger screen.

Cupcake uses a wider layout on tablets and on foldables or large phones in landscape.

## Navigation rail

The bottom tab bar used on a phone becomes a side navigation rail on a tablet, keeping Protocols, Sessions, Jobs,
Storage and More reachable with a single tap without taking up width that could otherwise show more content.

![](shot:gui-android-tablet/tablet-protocols)

## Two-pane lists

Lists and the selected item's detail sit side by side instead of the detail covering the list. Selecting a different
item updates the detail pane, and the back button or back gesture clears the selection before leaving the screen.

### Protocols

Selecting a protocol shows its sections, durations and sync state next to the list. **Start Session**, editing and the
overflow menu all work from the detail pane. See [Protocols]({filename}protocols.md).

![](shot:gui-android-tablet/tablet-protocol-detail)

### Sessions

The session list stays visible beside the open session, so you can move between runs without losing your place. Steps,
reagent checklists, timers and annotations work exactly as on a phone. See [Sessions]({filename}sessions.md).

![](shot:gui-android-tablet/tablet-session-detail)

### Jobs

Jobs shows its list beside the selected job's funding, lab group, staff and metadata summary card. Tapping **Open Editor** opens the metadata editor full screen across the tablet in **Grid** layout with a frozen sample column, pinned column headers, and spreadsheet tools, plus a toolbar toggle for **Grouped** layout. The export button in the toolbar exports the table as Excel or SDRF. See [Metadata editor]({filename}jobs.md#metadata-editor).

![](shot:gui-android-tablet/tablet-jobs)

![](shot:gui-android-tablet/tablet-job-detail)

![](shot:gui-android-tablet/metadata-editor-grid)

![](shot:gui-android-tablet/metadata-editor-grouped)

![](shot:gui-android-tablet/metadata-editor-export)

### Storage

Storage shows the current location's sub-locations and reagents beside the selected reagent's quantity, history,
metadata and documents. See [Storage]({filename}storage.md).

![](shot:gui-android-tablet/tablet-storage)

### Instruments, Projects and Lab Groups

Screens opened from **More**, such as Instruments, Projects, Lab Groups and session folders, open as full-screen pages
with the same list and detail layout. Use back to return to the navigation rail. See
[Instruments]({filename}instruments.md).

![](shot:gui-android-tablet/tablet-instruments)

![](shot:gui-android-tablet/tablet-projects)

## Bench Mode

Bench Mode splits into two panes on a tablet: the current step's instructions, timer and **Mark Step Done** on the left,
and live status, hotkeys and controllers, and recent step notes on the right. The command bar stays at
the bottom. See [Bench Mode]({filename}bench-mode.md).

![](shot:gui-android-tablet/bench-mode-tablet)

## Keyboards, keypads and foot pedals

A tablet on a stand works well with a hardware keyboard or a Bluetooth keypad. The session screen has its own
[keyboard shortcuts]({filename}sessions.md#keyboard-shortcuts), and Bench Mode accepts
[hardware triggers and HID hotkeys]({filename}bench-mode.md#hardware-triggers-and-hid-hotkeys) from keyboards, macro pads,
foot pedals and headset buttons.
