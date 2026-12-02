Title: Releasing
Order: 11
Summary: Releasing the backend and its images, the npm libraries and the appliance images, and deploying a release.

## Backend and images

Publishing a release `0.0.N` of `noatgnu/cupcake_vanilla` starts `publish-images.yml`. It builds every image for
amd64 and arm64, joins each pair into one tag, then saves the images to the download mirror. A run can also be
started by hand with a tag.

| Image | Dockerfile |
|---|---|
| `cupcake-vanilla` | `dockerfiles/Dockerfile` |
| `cupcake-vanilla-ng` | `dockerfiles/Dockerfile-caprover-frontend` |
| `cupcake-webgui` | `dockerfiles/Dockerfile-caprover-lims-frontend` |
| `cupcake-transcribe-worker` | `dockerfiles/Dockerfile-transcribe-worker` |
| `cupcake-nfs-server` | `dockerfiles/Dockerfile-nfs-server` |

A build that fails on a download, such as a prebuilt binary that GitHub does not serve that moment, can be run again
on its own:

```bash
gh run list --workflow publish-images.yml --limit 1
gh run rerun <run id> --failed
```

## npm libraries

1. Raise the version in `projects/<library>/package.json` of cupcake-vanilla-ng and build it:

    ```bash
    npx ng build @noatgnu/cupcake-vanilla
    ```

2. The maintainer publishes it to npm by hand. Scripts and agents do not publish.
3. Wait until npm serves the new version:

    ```bash
    npm view @noatgnu/cupcake-vanilla version --prefer-online
    ```

4. Update the apps with npm 10.9.8, the npm of Node 22.23.2, and check them. From the Cupcake update to 1.4.23:

    ```bash
    source ~/.nvm/nvm.sh && nvm use 22.23.2
    npm install @noatgnu/cupcake-vanilla@^1.4.23 --prefer-online
    npx ng build
    npx ng test --watch=false --browsers=ChromeHeadlessNoSandbox
    ```

Lockfiles are written with npm 10.9.8 only, never npm 11.

## Deploying to an instance

`tools/set_tag.py` in `provision/client-tests` deploys a tag to an instance on cupcake-master and waits for the
update. The instance must be active. From the 0.0.47 deploy to docs-cupcake:

```bash
poetry run python tools/set_tag.py https://cupcake-k3s-1.your-tailnet.ts.net docs-cupcake 0.0.47 \
    --credentials cupcake-k3s-credentials.txt
```

```text
18:08 200 {"id":"...","slug":"docs-cupcake","state":"active","image_tag":"0.0.47","frontend_image_tag":"0.0.47",...}
18:10  Succeeded Update <your email> 2026-12-01 18:08 18:10:39 ...
```

## A new instance for the tests

1. On cupcake-master, create the instance with **Frontend** set to the full app.
2. Add the Cupcake Vanilla host, `<instance>-vanilla.local`:

    ```bash
    poetry run python tools/configure_instance.py https://cupcake-k3s-1.your-tailnet.ts.net docs-cupcake \
        --credentials cupcake-k3s-credentials.txt
    ```

3. Wait for the tasks provisioning queues: **Sync schemas**, then **Load column templates**. An instance provisioned
   by a cupcake-master without them gets both from **Sync Schemas** and **Load Column Templates** under
   **Maintenance**.

## Appliance images

`build-appliance-images.yml` in cupcake-webgui is started by hand, with the branches or tags of the backend, Cupcake
and Cupcake Vanilla to build. It loads the ontologies into a database on the runner, dumps it as the seed database,
and restores it in the image. The schema files are written in the image after the restore:

```bash
/opt/cupcake/venv/bin/python manage.py sync_schemas
test -s /opt/cupcake/backend/media/schemas/ms-proteomics.pkl
```
