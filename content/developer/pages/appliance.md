Title: The appliance
Order: 18
Summary: What the appliance image holds, what it does on first boot, and the settings it reads.

## Image

`build-appliance-images.yml` in cupcake-webgui builds the Raspberry Pi image with pi-gen, from the branches or tags
of the backend, Cupcake and Cupcake Vanilla it is given. The image has the backend and its RQ and transcription
workers as systemd services, both apps behind nginx, PostgreSQL, Redis, Tailscale, and the managers that let the
backend change storage, Wi-Fi, plugins and power. The provisioning scripts are in `provision/scripts`, numbered in
the order they run.

## First boot

`first-boot.sh`, written by `provision/scripts/04-backend.sh`, reads its settings from the boot partition or a USB
stick labelled `CUPCAKECFG`, and removes each file once it is applied:

| File | Sets up |
|---|---|
| `cupcake-wifi.txt` | The Wi-Fi network, including WPA2 Enterprise networks |
| `cupcake-tailscale.txt` | Joining a tailnet with an auth key |
| `cupcake-storage.txt` | Media and backups on a USB drive, an NFS share or an SMB share |
| `cupcake-cloudflared.txt` | A Cloudflare tunnel |
| `cupcake-selftest.txt` | The self-test, see [Testing on an appliance]({filename}testing-appliance.md) |

Each setting is described in its example in `provision/config-examples`. First boot also makes the machine's own
secrets and passwords, and writes the logins to `cupcake-credentials.txt` next to the settings.

## Storage

`configure-storage.sh` mounts the drive at `/mnt/cupcake-data`, copies the media folder onto it, checks that every
file arrived, and replaces `/opt/cupcake/backend/media` with a link to it. The backend and both workers wait for the
mount at boot and stop before it is unmounted.

## Tailscale

With an auth key, first boot tries to join the tailnet once, and `cupcake-tailscale-join.timer` tries again every
minute until it has joined; the key is deleted after that. Once joined, `cupcake-tailscale-https.timer` keeps an HTTPS
certificate for the appliance's Tailscale name and serves both apps with it.
