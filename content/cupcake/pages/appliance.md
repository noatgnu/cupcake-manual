Title: Running the appliance
Order: 16
Appliance: yes
Summary: Storage, backups, Wi-Fi, remote access, plugins and power on a Cupcake appliance.
Screens: admin/storage, admin/backup, admin/wifi, admin/remote-access, admin/plugins, admin/power
Apps: web

## Storage

**Storage Management** mounts a USB drive by its label, or an NFS or SMB share, at `/mnt/cupcake-data`.

## Backups

**Backup Management** backs up the database, the uploaded files, or both, to the mounted storage or another folder
under `/mnt/cupcake-data` or `/opt/cupcake/backups`, and lists the backups made.

## Wi-Fi

**WiFi Management** connects to a network with a password (WPA2 Personal) or an institutional account (WPA2
Enterprise, such as eduroam).

## Remote access

**Remote Access** shows whether the appliance is on a Tailscale tailnet or a Cloudflare tunnel, and the commands that
set them up.

## Plugins

**Plugins** lists the installed plugins and their state, starts, stops and restarts them, installs one from a
`.tar.gz` file, and uninstalls them.

![](shot:steps-cupcake/plugin-01-page)

To install a plugin:

1. Click **Choose plugin package** and pick the plugin's `.tar.gz` file. The page shows what the plugin adds.

    ![](shot:steps-cupcake/plugin-02-preview)

2. Click **Install**. The plugin is installed, registered and started, and appears in the list as **Running**.

    ![](shot:steps-cupcake/plugin-03-installed)

3. Click **Open** to see its page; its pages are also listed under **Plugins** in the side menu. The device
   temperature plugin, for example, shows the appliance's temperature now, over the last ten minutes, and its alerts.

    ![](shot:steps-cupcake/plugin-04-opened)

To stop a plugin, click **Stop**; **Start** runs it again.

![](shot:steps-cupcake/plugin-05-stopped)

To uninstall a plugin, click **Uninstall** and confirm. Its service, files and registration are removed.

![](shot:steps-cupcake/plugin-06-uninstall)

## Power

**Power** restarts the backend or the appliance, or shuts it down. After shutting down, wait until its lights stop
before unplugging it.
