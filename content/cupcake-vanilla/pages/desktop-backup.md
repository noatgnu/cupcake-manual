Title: Desktop app backup and restore
Order: 14
Summary: Backing up and restoring the SQLite database and uploaded media in the Cupcake Vanilla Desktop (Wails) app on macOS, Windows, and Linux.

The **Cupcake Vanilla Desktop** app (`cupcake-vanilla-wails`) runs a bundled local Django backend, SQLite database, and
media folder on macOS, Windows, and Linux. Its backup manager creates local database and media backups using Django's
`dbbackup` and `mediabackup` management commands and restores them from the **System Management** window.

> **Looking for appliance or server backups?** See [Running the appliance]({filename}appliance.md) for appliance storage
> and backups. For exporting individual SDRF metadata tables as `.tsv` or `.xlsx` files, see
> [Importing, exporting and validating]({filename}import-export.md).

## Opening System Management

In the Cupcake Vanilla Desktop application menu bar, choose **Management -> Database Setup**.

![](shot:steps-vanilla/desktop-backup-01-management)

The right-hand command list shows current backup counts next to each backup and restore command:

- **Database Backup**: dumps the local SQLite database into the configured backup directory.
- **Media Backup**: archives uploaded media files into the backup directory.
- **Restore Database**: restores the SQLite database from the newest database backup in the backup directory.
- **Restore Media**: restores uploaded media files from the newest media backup in the backup directory.
- **Import Pre-built Database**: replaces the local SQLite database with a pre-populated SQLite file you select.

## Creating a backup

1. Open **Management -> Database Setup**.
2. Click **Run** next to **Database Backup** to back up the SQLite database.
3. Click **Run** next to **Media Backup** to archive uploaded media files.
4. Watch the **Output** console at the bottom of the window for live progress and confirmation.

![](shot:steps-vanilla/desktop-backup-02-output)

## Where backups are stored and copying them off-computer

By default, Cupcake Vanilla Desktop writes backups under `<User Data Folder>/backend/backups` (unless you have
configured a custom backup directory).

1. Choose **Management -> Open User Data Folder** in the menu bar to open your local data folder in Finder, File
   Explorer, or your Linux file manager.
2. Open the `backend/backups` folder and copy the generated database and media backup archives to external storage or
   institutional backup storage so your metadata tables survive hardware failure.

## Restoring from a backup

1. Ensure the backup archives you want to restore are present in the configured backup directory (by default
   `<User Data Folder>/backend/backups`).
2. Open **Management -> Database Setup**.
3. Click **Run** next to **Restore Database** to restore the latest database backup, and click **Run** next to
   **Restore Media** to restore the latest media archive.
4. Wait for the **Output** console to report completion, then refresh or restart the desktop app if prompted.

## Automatic backups during backend updates

When you update the bundled backend in **Management -> Backend Setup**, Cupcake Vanilla Desktop can automatically create
a database and media backup before applying the update so you can roll back if an upgrade fails.
