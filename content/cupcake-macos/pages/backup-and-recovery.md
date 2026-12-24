Title: Backup, restore and recovery
Order: 10
Summary: Exporting encrypted off-device backups on macOS, restoring them offline across Apple and Android devices, reconciling changes with a server, and recovering from a failed upgrade.

Cupcake for Mac stores your local notebook inside the app's local storage, including offline protocols, sessions,
annotations, metadata tables, and cached lab data. Exporting encrypted `.cupcakebackup` files off your Mac protects your
work against hardware failure or accidental deletion and lets you move notebooks between macOS, iOS, iPadOS, and Android
devices.

> **Using the Cupcake Desktop (Wails) app on macOS, Windows, or Linux?** Cupcake Desktop runs a bundled local Django
> server with SQLite and backs up via **Management > Database Setup** (`Database Backup`, `Media Backup`, `Restore
> Database`, `Restore Media`). This page covers the native **Cupcake for Mac** client and its portable encrypted
> `.cupcakebackup` format.

## Exporting an encrypted backup

1. Open Settings from the **Cupcake** menu's **Settings…** (⌘,) and select **Backup & Restore**.

    ![](shot:steps-macos/backup-02-settings)

2. Check **Active Notebook** and **Last Verified Backup** to confirm which notebook you are exporting.
3. Click **Export Encrypted Backup…**.

    ![](shot:steps-macos/backup-03-export-sheet)

4. Enter a passphrase of at least 8 characters and confirm it in **Confirm passphrase**. Cupcake never stores this
   passphrase. If you lose it, the backup cannot be opened or recovered.
5. If you are signed in and online and the notebook references synced media stored only on the server, keep **Download
   synced server attachments** enabled to fetch those files before encryption so they are available offline if restored.
   Turn it off if you only want local data and metadata backed up; any server-only files not downloaded are recorded as
   excluded attachments.
6. Click **Create & Verify Backup…**. Cupcake stages a consistent copy of the notebook, encrypts it into a
   `.cupcakebackup` archive, and decrypts and verifies its SHA-256 hashes before opening the Save panel.
7. Save the `.cupcakebackup` file to an off-device location such as iCloud Drive, an external drive, or lab backup
   storage. After saving, Cupcake reads the saved file back to verify its checksum and updates **Last Verified Backup**.

## Restoring an encrypted backup offline

You can restore a `.cupcakebackup` created on macOS, iOS, iPadOS, or Android without signing in or connecting to a
network:

- From the sign-in screen, click **Restore from Backup…**.
- From an open notebook, open **Settings…** (⌘,), select **Backup & Restore**, and click **Restore from .cupcakebackup
  File…**.
- You can also double-click a `.cupcakebackup` file in Finder to open the restore sheet with that file pre-selected.

![](shot:steps-macos/backup-04-restore-sheet)

In **Restore Encrypted Backup**:

1. Click **Choose Backup File…** (if a file is not already selected) and select your `.cupcakebackup` file.
2. Enter the backup passphrase.
3. Optionally enter a custom name in **Notebook Name (Optional)**, or leave it blank to use the source notebook name.
4. Click **Restore Offline Notebook**.

Cupcake decrypts the archive, verifies every checksum and cross-record link, and imports the notebook into an isolated
local store with its own attachments directory. Existing notebooks on your Mac are not modified.

Click **Open Restored Notebook** to browse and work in the restored copy. While a restored notebook is active:

![](shot:steps-macos/backup-01-restored-banner)

- A banner at the top of the window confirms that you are viewing a restored offline copy and that no data is being sent
  to a server.
- Under **Settings…** -> **Backup & Restore**, the **Active Restored Offline Notebook** section shows the source
  platform, source app and schema versions, source server and account (if any), **Excluded Server Attachments**, and
  **Paused Unsynced Changes**.
- Any unsynced edits or uploads that were queued on the source device are kept paused and are never sent automatically,
  even when your Mac is online or signed in to a server.
- You can open restored notebooks alongside other instances in separate windows or switch between them from the sign-in
  screen and **Backup & Restore**. Deleting a restored copy removes only the local restored store and its attachments;
  your original `.cupcakebackup` file is untouched.

## Reconnecting and reconciling with a server

When you want to bring local records or paused changes from a restored offline notebook back to a Cupcake server:

1. Make sure you have signed in to the target server instance at least once on this Mac.
2. Open the restored notebook, open **Settings…** (⌘,) -> **Backup & Restore**, and click **Reconnect & Reconcile with
   Server…**.

    ![](shot:steps-macos/backup-05-reconcile-sheet)

3. Choose the **Target Server** from your known instances and review **Server Identity Check**:
   - **Matches source server and account**: eligible paused changes are pre-selected for review.
   - **Same server, different account**: review each change carefully; nothing is pre-selected.
   - **Offline standalone notebook**: local records can be imported into the target server.
   - **Different server**: server-bound edits and deletes are blocked so changes are not replayed against the wrong
     server.
4. Under **Paused Pending Operations Review**, toggle on only the eligible operations you want queued into the target
   server's outbox, or click **Discard Paused Change** to drop an obsolete change from the restored copy. Unchecked
   operations stay paused in the restored copy. Note that paused operations imported from an Android backup stay blocked
   from automatic replay and should be reviewed manually or discarded.
5. Click **Apply Selected Reconciliation** to copy new local records, attachments, and approved operations into the
   target instance cache.
6. Click **Switch to <server> & Sync** to switch to the target server and start syncing.

## Safe upgrades and recovering from a Recovery Copy ZIP

When you update Cupcake, database upgrades are staged in a separate copy before becoming active. Cupcake keeps the
previous generation on disk until the upgraded store has successfully opened across two launches.

If a local notebook store cannot be opened after an update or storage fault, Cupcake displays the **Notebook
Unavailable** view instead of wiping your data:

1. Click **Try Again** first if the issue may be temporary (for example, low free disk space).
2. Click **Save Recovery Copy** to export `Cupcake Notebook Recovery.zip` to a private location. Note that a recovery
   ZIP contains unencrypted notebook files, so keep it somewhere private.

To recover a saved recovery ZIP once Cupcake is open:

1. Open **Settings…** (⌘,) -> **Backup & Restore**.
2. Click **Recover from Recovery ZIP…** and select the saved `.zip` file.
3. Cupcake validates the archive, imports the notebook into an isolated restored offline copy, and opens it so you can
   inspect your work and export a portable encrypted `.cupcakebackup` file.
