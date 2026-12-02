Title: Plugins
Order: 19
Summary: A plugin's package and manifest, how it is installed, and how the backend talks to it.

A plugin is a small web service the backend talks to. Browsers never call a plugin: the backend fetches what a
plugin's page shows and passes it on. `noatgnu/cupcake-plugin-temperature` is the reference plugin and is used by
the client tests.

## Package

A `.tar.gz` with `run.sh` and `manifest.json` at its top level. The manifest of the temperature plugin:

```json
{
  "name": "device-temperature",
  "displayName": "Device temperature",
  "version": "1.0.0",
  "port": 8102,
  "description": "Reports the temperature of the appliance every few seconds",
  "nav": [
    { "label": "Device temperature", "icon": "bi bi-thermometer-half", "path": "temperature" }
  ],
  "pages": [
    {
      "path": "temperature",
      "title": "Device temperature",
      "widgets": [
        { "id": "current", "type": "card", "title": "Now", "endpoint": "/api/current" },
        { "id": "history", "type": "chart", "title": "Last 10 minutes", "endpoint": "/api/history" },
        { "id": "alerts", "type": "list", "title": "Alerts", "endpoint": "/api/alerts", "fields": ["time", "message"] }
      ]
    }
  ]
}
```

Each page is listed under **Plugins** in Cupcake's side menu. A widget's `endpoint` is fetched through the backend;
the widget types are `card`, `chart`, `list`, `table` and `form`.

## Installing

On an appliance, staff install a package from **Admin**, **Plugins**: the package is checked and shown, then
installed, registered and started. Through the API, as `test_gui_steps_plugins.py` checks it:

| Request | Does |
|---|---|
| `POST /api/v1/appliance/plugin-upload/` with the file | Checks the package and returns an `upload_id` and what it adds |
| `POST /api/v1/appliance/plugin-install-upload/` with the `upload_id` | Installs it on a free local port, registers it, writes its settings and starts it |
| `POST /api/v1/appliance/plugin-control/` | Starts, stops or restarts it |
| `POST /api/v1/appliance/plugin-uninstall/` | Removes its service, files and registration |
| `GET /api/v1/plugins/{id}/call/?endpoint=/api/current` | Calls an endpoint of its manifest and returns the answer |

The settings written for a plugin are `PLUGIN_TOKEN`, `CUPCAKE_BACKEND`, `PLUGIN_BASE_URL`, `PLUGIN_HOST` and
`PLUGIN_PORT`, in `/etc/cupcake/plugins/<name>.env`.

## Talking to the backend

On start, a plugin announces itself to `POST /api/v1/plugins/startup/`, signed with its token; the backend checks the
plugin at its `PLUGIN_BASE_URL` and gives it a callback key. Every endpoint of a plugin except `/health` requires
that key. A plugin sends live updates to the people viewing its page with `POST /api/v1/plugins/push/`, and its
progress with `POST /api/v1/plugins/report-progress/`.

To run a plugin outside an appliance, register it first as staff with `POST /api/v1/plugins/register/` to get its
token, then, from the temperature plugin's README:

```bash
PLUGIN_TOKEN=<token> CUPCAKE_BACKEND=http://localhost:8000 PLUGIN_BASE_URL=http://localhost:8102 python3 plugin.py
```
