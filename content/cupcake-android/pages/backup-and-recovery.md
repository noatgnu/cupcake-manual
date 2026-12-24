Title: Backup, restore and recovery
Order: 12
Summary: Exporting encrypted off-device backups on Android, restoring them offline across Android and Apple devices, reconciling changes with a server, and recovering from a failed upgrade.

Cupcake for Android stores your local notebook on your phone or tablet, including offline protocols, sessions,
annotations, metadata tables, and cached lab data. Because app storage is deleted if you uninstall the app or lose the
device, exporting encrypted `.cupcakebackup` files off your device protects your work and lets you move notebooks
between Android and Apple devices.

## Exporting an encrypted backup

1. Open the **More** tab and tap **Backup & Restore** under **Settings**.

    ![](shot:steps-android/backup-02-settings)

2. Check **Active notebook** and **Last verified backup** in the **Encrypted Backup Export** card to confirm which
   notebook you are exporting.
3. Tap **Export Encrypted Backup**.

    ![](shot:steps-android/backup-03-export-sheet)

4. Enter a passphrase of at least 8 characters and confirm it in **Confirm passphrase**. Cupcake never stores this
   passphrase. If you forget it, the backup cannot be opened or recovered.
5. If you are signed in and online and the notebook references synced media stored only on the server, keep **Download
   synced server attachment(s) before encrypting** checked to fetch those files before encryption so they are available
   offline if restored. Uncheck it if you only want local data and metadata backed up; any server-only files not
   downloaded are listed as excluded attachments.
6. Tap **Create & Verify**. Cupcake stages a consistent copy of the notebook, encrypts it into a `.cupcakebackup`
   archive, and decrypts and verifies its SHA-256 hashes before opening the system document picker.
7. Choose an off-device destination such as cloud storage or an external drive. After saving, Cupcake reads the saved
   file back to verify its checksum and updates **Last verified backup**.

## Restoring an encrypted backup offline

You can restore a `.cupcakebackup` created on Android, iOS, iPadOS, or macOS without signing in or connecting to a
network:

- From the welcome or **Cupcake Notebooks** screen, tap **Restore from Backup** (or **Restore Backup** on wide tablet
  screens).
- From an open notebook, open **More** -> **Backup & Restore** and tap **Restore from .cupcakebackup File**.

![](shot:steps-android/backup-04-restore-sheet)

In **Restore Encrypted Backup**:

1. Tap **Choose .cupcakebackup File** and select your backup file.
2. Enter the **Backup passphrase**.
3. Optionally enter a custom name in **Notebook name (optional)**, or leave it blank to use the source notebook name.
4. Tap **Restore**.

Cupcake decrypts the archive, verifies every checksum and cross-record link, and imports the notebook into an isolated
local database with its own attachments directory. Existing notebooks on your device are not modified.

Tap **Open Restored Notebook** to browse and work in the restored copy. While a restored notebook is active:

![](shot:steps-android/backup-01-restored-banner)

- A banner at the top of the screen confirms that you are viewing a restored offline copy and that no data is being sent
  to a server.
- Under **More** -> **Backup & Restore**, the **Active Restored Offline Notebook** card shows the source platform,
  source app and schema versions, source server and account (if any), **Excluded server attachments**, and **Paused
  unsynced changes**.
- Any unsynced edits or uploads that were queued on the source device are kept paused and are never sent automatically,
  even when your device is online or signed in to a server.
- You can switch between restored notebooks and server instances via **More** -> **Switch Notebook** or **Saved Restored
  Notebooks** in **Backup & Restore**. Deleting a restored copy removes only the local restored database and its
  attachments; your original `.cupcakebackup` file is untouched.

## Reconnecting and reconciling with a server

When you want to bring local records or paused changes from a restored offline notebook back to a Cupcake server:

1. Make sure you have signed in to the target server instance at least once on this device.
2. Open the restored notebook, go to **More** -> **Backup & Restore**, and tap **Reconnect & Reconcile with Server**.

    ![](shot:steps-android/backup-05-reconcile-sheet)

3. Select the **Target Server** (if you have more than one known instance) and review the server identity check:
   - **Verified: matches source server and account**: eligible paused changes are pre-checked for review.
   - **Same server, different account**: review each change carefully; nothing is pre-checked.
   - **Offline standalone notebook**: local records can be imported into the target server.
   - **Different server**: server-bound edits and deletes are blocked so changes are not replayed against the wrong
     server.
4. Under **Paused Operations**, check only the eligible operations you want queued into the target server's outbox, or
   tap **Discard Paused Change** to drop an obsolete change from the restored copy. Unchecked operations stay paused in
   the restored copy. Note that paused operations imported from an Apple backup stay blocked from automatic replay and
   should be reviewed manually or discarded.
5. Tap **Apply Selected** to copy new local records, attachments, and approved operations into the target instance
   database.
6. Tap **Switch & Sync** to switch to the target server and start syncing.

## Safe upgrades and recovering from a Recovery Copy ZIP

When you update Cupcake, database upgrades are staged in a separate copy before becoming active. Cupcake keeps the
previous generation on the device until the upgraded database has successfully opened across two launches.

If a local notebook cannot be opened after an update or storage fault, Cupcake shows the **Notebook unavailable** screen
instead of wiping your data:

1. Tap **Try again** first if the issue may be temporary (for example, low free storage).
2. Tap **Save recovery copy** to export the recovery ZIP through the system file picker to a private location. Note that
   a recovery ZIP contains unencrypted notebook data, so store it somewhere private.
3. Tap **Choose another notebook** if you want to switch to another saved notebook on the device.

To recover a saved recovery ZIP once Cupcake is open:

1. Open **More** -> **Backup & Restore**.
2. Tap **Recover from Recovery ZIP** and select the saved `.zip` file.
3. Cupcake validates the archive, runs any needed database upgrade on a staged copy, imports the notebook into an
   isolated restored offline copy, and opens it so you can inspect your work and export a portable encrypted
   `.cupcakebackup` file.
