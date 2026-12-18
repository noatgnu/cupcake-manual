Title: The desktop app
Order: 14
Summary: Installing and starting the Cupcake Vanilla desktop app on macOS, Windows and Linux, and what its first start sets up.
Apps: desktop

The Cupcake Vanilla desktop app runs the whole of Cupcake Vanilla on one computer: its own backend, database and
background workers, with no server to set up. It runs on macOS, Windows and Linux, and opens the same pages as the web
version in its main window. Everything it keeps stays on the computer, in its data folder.

## The first start

The first time it opens, the desktop app downloads the backend, the part of Cupcake Vanilla that keeps the data, and
asks how to run it.

- **Portable** brings its own Python, so nothing else needs to be installed. Pick a version, newest first, and choose
  **Begin Download**.

  ![](shot:cupcake-vanilla-wails-launcher/setup-01-backend-portable)

- **Native** uses a Python installed on this computer, or one installed for you by uv. Pick the version and the Python,
  then choose **Start Orchestration**. Use it when no portable version is offered for your system.

  ![](shot:cupcake-vanilla-wails-launcher/setup-02-backend-native)

The download shows its progress, and the desktop app starts the backend as soon as it has finished.

![](shot:cupcake-vanilla-wails-launcher/setup-03-backend-downloading)

When a download fails, the window says why and offers **Retry**. If GitHub cannot be reached, no portable version is
listed until it can.

![](shot:cupcake-vanilla-wails-launcher/setup-05-backend-failed)

Background tasks such as exports and validation need a small cache server, Valkey. If the computer does not have one,
the desktop app downloads it once.

![](shot:cupcake-vanilla-wails-launcher/setup-06-valkey)

## The admin account

Once the backend runs for the first time, the desktop app asks for the first account, which is the administrator. Tick
**Sign in automatically with this account** to open the app signed in from then on; see
[Desktop app: sign-in, passwords and logs]({filename}desktop-sign-in.md). **Skip** leaves it for later.

![](shot:cupcake-vanilla-wails-launcher/setup-09-admin-account)

## Starting

Each start, a small window follows the services as they come up: the database, Python, the backend's updates to the
database, the cache server, the web server and the background worker. The main window opens when all of them run.

![](shot:cupcake-vanilla-wails-launcher/start-01-splash)

## Quitting

Closing the main window asks first, because it stops the backend and every background task with it. The next start
brings them back.

## The Management menu

The desktop app adds a **Management** menu to the menu bar:

- **Database Setup** loads reference data: SDRF schemas, column templates and ontologies; see
  [Desktop app: reference data]({filename}desktop-reference-data.md).
- **Backend Setup** shows the progress of setting up the backend.
- **Backup and Update** makes and restores backups and installs other backend versions; see
  [Desktop app: backups and updates]({filename}desktop-backup.md).
- **Reset Password** and **Sign-in** look after the accounts and how the app signs in; see
  [Desktop app: sign-in, passwords and logs]({filename}desktop-sign-in.md).
- **Open User Data Folder** and **Open Log File** open the data folder and today's log.
- **Debug Panel** shows the backend's log as it runs.

## Where the data is kept

The data folder holds the backend, the database, uploaded files, backups and logs:

| System | Data folder |
|---|---|
| macOS | `~/Library/Application Support/cupcake-vanilla` |
| Windows | `%AppData%\cupcake-vanilla` |
| Linux | `~/.config/cupcake-vanilla` |
