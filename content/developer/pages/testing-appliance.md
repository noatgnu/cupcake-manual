Title: Testing on an appliance
Order: 14
Summary: Running every client test against an appliance, including the screens only an appliance has.

An appliance serves Cupcake Vanilla on port 443 and Cupcake on 8443 of its Tailscale name. Its web login is the
first `username:` and `password:` in the `cupcake-credentials.txt` it writes on first boot. From the run on an
appliance, in `provision/client-tests`:

```bash
C=cupcake-credentials.txt
H=cupcake-1.your-tailnet.ts.net
CUPCAKE_HOST=$H CUPCAKE_VANILLA_URL=https://$H/ CUPCAKE_URL=https://$H:8443/ \
CUPCAKE_USERNAME="$(awk '/username:/{print $2; exit}' $C)" \
CUPCAKE_PASSWORD="$(awk '/password:/{print $2; exit}' $C)" \
CUPCAKE_ALLOW_WRITES=1 CUPCAKE_ALLOW_RESTART=1 CUPCAKE_VOCABULARY_TERMS=100000 \
CUPCAKE_SDRF_FILE="PXD030304.sdrf(1).tsv" CUPCAKE_PLUGIN_PACKAGE=device-temperature-1.0.0.tar.gz \
CUPCAKE_TIMINGS_FILE=/tmp/appliance-timings.json \
CUPCAKE_SCREENSHOTS_DIR=/tmp/appliance-run CUPCAKE_SCREENSHOTS_LABEL="appliance image of 2026-12-01" \
poetry run pytest -q -rfEs --tb=short -p no:cacheprovider
```

```text
229 passed, 3 failed, 7 skipped in 1388.67s (0:23:08)
```

The three failed tests of that run pass with `modal()`, which waits for a dialog's requests (see
[Screenshots for the manuals]({filename}screenshots.md)).

| Setting | Does |
|---|---|
| `CUPCAKE_APPLIANCE` | Left unset on an appliance; `0` skips storage, backup, Wi-Fi, remote access, plugins and power |
| `CUPCAKE_ALLOW_RESTART=1` | Restarts the backend once; rebooting and shutting down are never run |
| `CUPCAKE_VOCABULARY_TERMS` | Size of the large vocabulary imported by the vocabulary tests |
| `CUPCAKE_SDRF_FILE` | The large SDRF file for the performance tests, such as PXD030304 with 6862 samples |
| `CUPCAKE_PLUGIN_PACKAGE` | The device temperature plugin's package, for the plugin install steps |

The full list is in the docstring of `conftest.py`.

## The self-test

An appliance can test itself on first boot: with `cupcake-selftest.txt` on its config stick or boot partition, it
runs the first-boot, service, transcription and storage checks, reboots once to check that storage survives, and
writes `cupcake-selftest-report.txt` and `.json` next to the request. The JSON report keeps the last NetworkManager
lines of each stage, including Wi-Fi's authentication and connection steps.
