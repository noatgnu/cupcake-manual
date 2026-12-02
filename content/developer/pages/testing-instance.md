Title: Testing on an instance
Order: 13
Summary: Running the client tests against an instance on cupcake-master, and cupcake-master's own tests.

## The client tests

`tools/run_instance.py` in `provision/client-tests` signs in to cupcake-master, resets the instance's admin
password, waits for the instance's tasks, reads the new password from the instance's page, saves the cluster's
certificate authority and runs the tests. The instance needs the full app, its `<instance>-vanilla.local` host and its
schemas and column templates; see [Releasing]({filename}releasing.md).

From the check of the tool against docs-cupcake:

```bash
poetry run python tools/run_instance.py https://cupcake-k3s-1.your-tailnet.ts.net docs-cupcake \
    --credentials cupcake-k3s-credentials.txt --node 100.x.y.z --work /tmp/docs-run \
    --reset-admin --label 0.0.47 "test_gui.py::test_signing_in_through_the_login_form"
```

```text
18:28 instance tasks finished
18:28 running test_gui.py::test_signing_in_through_the_login_form
2 passed in 9.41s
```

`--node` is the k3s node's address: `docs-cupcake.local` and `docs-cupcake-vanilla.local` are resolved to it. Without
test names, the run takes `test_gui.py` and `test_gui_steps.py`; the screenshots for the manuals come from the screen
tour and every step test:

```bash
poetry run python tools/run_instance.py https://cupcake-k3s-1.your-tailnet.ts.net docs-cupcake \
    --credentials cupcake-k3s-credentials.txt --node 100.x.y.z --work /tmp/docs-run --reset-admin \
    --label 0.0.47 test_api.py test_gui.py test_gui_steps*.py
```

The screens only an appliance has are skipped. The admin password is shown on the instance's page once; run with
`--reset-admin` to get a new one. Other options, such as `-s`, `-k` or `-x`, are passed to pytest.

## cupcake-master's own tests

The client tests of cupcake-master, in its `client-tests` folder, sign in to the master and take its manual's
screenshots. With `MASTER_ALLOW_WRITES=1` they also run the operations that change it and undo them; with
`MASTER_INSTANCE` they use an existing instance for those, and suspend and resume it:

```bash
MASTER_URL=https://cupcake-k3s-1.your-tailnet.ts.net MASTER_CREDENTIALS_FILE=cupcake-k3s-credentials.txt \
MASTER_ALLOW_WRITES=1 MASTER_INSTANCE=docs-cupcake MASTER_SCREENSHOTS_DIR=/tmp/master-run \
MASTER_SCREENSHOTS_LABEL="cupcake-master v0.0.6" poetry run pytest -q -rfEs client-tests
```

```text
22 passed, 3 skipped
```

Creating an instance is skipped without `MASTER_ALLOW_PROVISIONING=1`, and the k3s node's setup page without
`MASTER_PROGRESS_URL`.
