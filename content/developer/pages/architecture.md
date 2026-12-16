Title: Architecture
Order: 02
Summary: The repositories, what each holds, and how they fit together.

## Repositories

| Repository | Holds |
|---|---|
| `noatgnu/cupcake_vanilla` | The Django backend and the Dockerfiles of every image |
| `noatgnu/cupcake-vanilla-ng` | The Angular libraries, the Cupcake Vanilla app, its desktop app (`cupcake-vanilla-wails`) and the Excel add-in |
| `noatgnu/cupcake-webgui` | The Cupcake app, its desktop app (`cupcake-wails`), the appliance and k3s node provisioning, and the client tests |
| cupcake-master (private) | The manager of instances on a k3s cluster, with its Helm chart and Ansible playbooks |
| `noatgnu/cupcake-manual` | The manuals, built with Pelican from Markdown and the client tests' screenshots |
| `noatgnu/cupcake-plugin-temperature` | The reference plugin, used to test the plugin system |
| `noatgnu/CupcakeiOS` | Cupcake for iOS, iPadOS and macOS, its watch app, and the tutorial notebook's source |
| `noatgnu/CupcakeLIMSAndroid` | Cupcake for Android and its Wear OS app |
| `noatgnu/cupcake-portable-format` | The notebook backup format both native apps write and read, with its example backups |

## Backend apps

The backend is one Django project of several apps:

| App | Module name | Covers |
|---|---|---|
| `ccc` | core | Users, lab groups, site settings, notifications, the appliance API and plugins |
| `ccv` | Vanilla | Metadata tables, templates, schemas, vocabularies, SDRF import and export |
| `ccm` | Macaron | Instruments, bookings, storage, reagents and instrument jobs |
| `ccmc` | Mint Chocolate | Messages and live sessions over WebRTC |
| `ccsc` | Salted Caramel | Billing |
| `ccrv` | Red Velvet | Projects, protocols and sessions |

An app's API is served only when its setting is on. From `cupcake_vanilla/urls.py`:

```python
if getattr(settings, "ENABLE_CUPCAKE_MINT_CHOCOLATE", False):
    urlpatterns += [
        path("api/v1/", include("ccmc.urls")),
    ]
```

The settings come from environment variables of the same name, `ENABLE_CUPCAKE_MACARON` and so on.

## Angular libraries

The libraries in `cupcake-vanilla-ng/projects/` are published to npm under `@noatgnu/`: `cupcake-core`,
`cupcake-vanilla`, `cupcake-macaron`, `cupcake-mint-chocolate`, `cupcake-salted-caramel`, `cupcake-red-velvet` and
`cupcake-protocols-io`. Everything that calls the backend is in a library; the apps use them. Cupcake Vanilla uses
core and vanilla; Cupcake uses all of them.

## Images and deployment

Every image is built from the backend repository, by `publish-images.yml` when a release is published. The frontend
images clone their app at `FRONTEND_COMMIT`: the app repository's `HEAD` at that moment, read with `git ls-remote`.

On cupcake-master an instance runs either the full Cupcake app or Cupcake Vanilla only. The provisioner turns that
choice into the module settings. From `provisioner/jobs.py`:

```python
"frontend_variant": config.frontend_variant,
"enable_macaron": config.modules_enabled,
"enable_mint_chocolate": config.modules_enabled,
"enable_salted_caramel": config.modules_enabled,
"enable_red_velvet": config.modules_enabled,
```

`modules_enabled` is true for the full frontend. The Helm chart passes them to the backend as
`ENABLE_CUPCAKE_MACARON` and the others, in `helm/cupcake/templates/configmap.yaml`.

The native apps call the same API as the web apps and keep a notebook on the device; see
[The Apple and Android apps]({filename}native.md).

An appliance runs everything on one Raspberry Pi, from an image built by `build-appliance-images.yml` in
cupcake-webgui: the backend and its workers as systemd services, both apps behind nginx, PostgreSQL and Redis.
