Title: Desktop app: backups and updates
Order: 16
Summary: Backing up and restoring the desktop app's database and files, and installing another version of its backend.
Apps: desktop

**Management -> Backup and Update** looks after the desktop app's backups and the version of its backend. Database
Setup also opens it, with **Backup and Update...** at its top.

> Running Cupcake Vanilla on an appliance or a server? See [Running the appliance]({filename}appliance.md). To save
> single tables as files, see [Importing, exporting and validating]({filename}import-export.md).

![](shot:cupcake-vanilla-wails-launcher/backup-update-01-overview)

## Making a backup

Choose **Back up now**. It backs up the database and the uploaded files, as two backups, and lists them. Each backup
shows when it was made and its size.

Backups go into the folder shown next to **Folder**: the `backend/backups` folder inside the
[data folder]({filename}desktop-app.md) at first. **Change...** picks another folder, such as one on an external drive
or one that is backed up, and **Use default** goes back to the first. **Open** shows the folder in Finder, File
Explorer or the file manager.

## Restoring a backup

Choose **Restore** next to the backup to go back to. Database and file backups are restored on their own, so restore
both to go back to one moment. The desktop app asks first, because a restore replaces what is there now.

![](shot:cupcake-vanilla-wails-launcher/backup-update-04-restore)

Reload the main window afterwards to see the restored data. **Delete** removes a backup for good, also after asking.

## Installing another backend version

**Installed** shows the backend version the desktop app runs, and **Install** lists the versions it can install, the
newest first. Pick one and choose **Install**:

1. The desktop app downloads the new version while Cupcake Vanilla keeps running.
2. It backs up the database and the files.
3. It stops the backend, puts the new version in its place and starts it.

![](shot:cupcake-vanilla-wails-launcher/backup-update-02-installing)

If the new version does not start, the desktop app puts the earlier version back by itself, with the database and
files from the backup, and says what went wrong.

## Going back to the earlier version

After an update, **Go back to** returns to the version that was installed before it. The database and files return to
how they were before the update, so changes made since then are lost; the desktop app asks first.

![](shot:cupcake-vanilla-wails-launcher/backup-update-03-updated)
