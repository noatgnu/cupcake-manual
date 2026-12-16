Title: Setting up
Order: 03
Summary: The tools, the repositories and the first build of each.

## Tools

| Tool | Version | For |
|---|---|---|
| Python and Poetry | Python 3.12 or later | The backend, cupcake-master, the client tests and the manuals |
| Node through nvm | 22.23.2, with its npm 10.9.8 | The Angular libraries and apps |
| Go and Wails | Go 1.26, Wails v3.0.0 | The desktop apps; `build.sh` installs the Wails CLI |
| Docker | | Redis, nginx and Collabora for local runs |
| Playwright's Chromium | | The browser tests of the libraries, the apps and the client tests |
| Xcode | 27.3 | The Apple apps |
| Android Studio | With its bundled JDK, and an Android 15 emulator named `cupcake_test` | The Android apps |

```bash
nvm install 22.23.2 && nvm use 22.23.2
npm --version
```

```text
10.9.8
```

## Repositories

```bash
git clone https://github.com/noatgnu/cupcake_vanilla.git
git clone https://github.com/noatgnu/cupcake-vanilla-ng.git
git clone https://github.com/noatgnu/cupcake-webgui.git
git clone https://github.com/noatgnu/cupcake-manual.git
git clone https://github.com/noatgnu/cupcake-plugin-temperature.git
git clone --recurse-submodules https://github.com/noatgnu/CupcakeiOS.git
git clone --recurse-submodules https://github.com/noatgnu/CupcakeLIMSAndroid.git
git clone https://github.com/noatgnu/cupcake-portable-format.git
```

The native apps hold `cupcake-portable-format` as a submodule; a clone made without `--recurse-submodules` gets it
with `git submodule update --init`.

cupcake-master is in a private repository; the maintainer gives access to it.

## First builds

| Repository | Install | Check |
|---|---|---|
| cupcake_vanilla | `poetry install` | The backend tests in [Testing]({filename}testing.md) |
| cupcake-vanilla-ng | `npm ci` | `npx ng build @noatgnu/cupcake-core`, then each library and `npx ng build cupcake-vanilla-ng` |
| cupcake-webgui | `npm ci` | `npx ng build` |
| cupcake-webgui/provision/client-tests | `poetry install`, then `poetry run playwright install chromium` | A run against a [local stack]({filename}testing-local.md) |
| cupcake-manual | `poetry install` | `poetry run pytest -q tests` |
| CupcakeiOS | Open `Cupcake.xcodeproj` | `xcodebuild build -project Cupcake.xcodeproj -scheme Cupcake -destination 'platform=macOS'` |
| CupcakeLIMSAndroid | `JAVA_HOME` set to Android Studio's JDK | `./gradlew :app:compileDebugKotlin` |
| cupcake-portable-format | Node 20 or later, no packages | `node tools/conformance.mjs` |

Libraries depend on `cupcake-core`; core is built first.

## Running Cupcake for development

The [local stack]({filename}testing-local.md) runs the backend, a worker, Redis and both apps on one machine, with
the apps built from the working copy. It is the setup the client tests are checked against when no instance or
appliance is free.
