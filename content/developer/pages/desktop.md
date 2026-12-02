Title: The desktop apps
Order: 07
Summary: How cupcake-wails and cupcake-vanilla-wails are built and what their Go backend does.

The desktop apps are Wails v3 apps: `cupcake-wails` in cupcake-webgui and `cupcake-vanilla-wails` in
cupcake-vanilla-ng. Each has two Angular frontends embedded in the binary, from `main.go`:

```go
//go:embed all:frontend/dist/browser
var setupAssets embed.FS

//go:embed all:mainapp/dist/browser
var mainAppAssets embed.FS
```

`frontend` is the setup window that downloads and starts the backend; `mainapp` is the app itself.

## Go backend

`backend/services` installs and runs everything the app needs on the user's machine:

| Service | Does |
|---|---|
| `backend_downloader`, `backend_updater` | Fetches the backend's releases and updates it |
| `uv_manager`, `python_manager` | Installs Python with uv and makes the backend's virtual environment |
| `backend_manager`, `process_tracker` | Starts, watches and stops the backend and its workers |
| `redis_manager`, `valkey_downloader` | Runs Valkey for the backend's cache and queues |
| `backup_manager`, `database` | Backs up and restores the app's database and media |
| `log_handler` | Writes, rotates and lists the app's log files |

## Building

`build.sh` in the app's folder takes a mode: `dev`, `release`, `debug`, `test`, `integration`, `all`,
`all-platforms`, `all-platforms-debug`, `clean` or `bindings`. It installs the Wails CLI it needs. The Go tests:

```bash
go test ./backend/services/ -count=1
go vet ./backend/services/
```

`wails.json` is at the top of the app's folder.
