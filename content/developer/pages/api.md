Title: Using the API
Order: 21
Summary: Signing in, paging, errors, background tasks and a table from an SDRF file, with code from the client tests.

The apps and the Excel add-in use the backend's REST API under `/api/v1/`; scripts can use it the same way. Every
endpoint is listed in the [API reference]({filename}api-reference.md). The examples below come from the client tests in
`cupcake/provision/client-tests`, which run them against real instances.

## Signing in

`POST /api/v1/auth/token/` with a username and password answers with an `access` and a `refresh` token. Requests send
the access token as a bearer token. From the `tokens` and `api` fixtures in `conftest.py`:

```python
response = requests.post(api_url + "auth/token/", json={"username": username, "password": password}, timeout=30)
tokens = response.json()
session = requests.Session()
session.headers["Authorization"] = f"Bearer {tokens['access']}"
```

`POST /api/v1/auth/token/refresh/` with `{"refresh": ...}` gives a new access token once the old one expires.

| Sign-in | Header | Used by |
|---|---|---|
| JWT | `Authorization: Bearer <access>` | The apps, the add-in and scripts |
| Device token | `Authorization: DeviceToken <token>` | Devices registered at `/api/v1/device-tokens/` |
| Plugin token | `Plugin-Token: <token>` | Plugins, with the token issued at registration |

## Field names and lists

Field names are snake_case in requests and answers; the npm libraries convert them to camelCase for the apps.

Lists are paged with `limit` and `offset`, 50 rows when no `limit` is given. An answer holds `count`, `next`,
`previous` and `results`. Most lists also take `search`. From `test_gui_steps.py`:

```python
body = owner.get(api_url + "metadata-tables/", params={"search": name, "limit": 10}, timeout=30).json()
tables = body["results"]
```

## Errors

| Answer | Body |
|---|---|
| A field of the request is not valid | Each field mapped to its messages, `{"name": ["This field is required."]}` |
| An action refuses the request | `{"error": "..."}` |
| Not signed in, not allowed, or not found | `{"detail": "..."}` |

Each operation in the API reference lists which of these it answers with.

## A table from an SDRF file

`POST /api/v1/metadata-tables/` creates a table, and `POST /api/v1/metadata-management/import_sdrf_file/` fills it from
an SDRF file sent as a form upload. From the `study_table` fixture in `test_gui_steps_tables.py`:

```python
table = owner.post(api_url + "metadata-tables/", json={"name": "Liver study", "sample_count": 12}, timeout=30).json()
with open("liver.sdrf.tsv", "rb") as handle:
    imported = owner.post(api_url + "metadata-management/import_sdrf_file/",
                          data={"metadata_table_id": table["id"], "replace_existing": "true"},
                          files={"file": ("liver.sdrf.tsv", handle, "text/tab-separated-values")}, timeout=300)
table = owner.get(api_url + f"metadata-tables/{table['id']}/", timeout=30).json()
```

`override_sample_count` sets the table's sample count to the file's number of rows; without it the table keeps the
larger of the two. `import_type` says which columns the import may write:

| `import_type` | Writes |
|---|---|
| `user_metadata` | Only the columns that are not `staff_only`; staff-only columns and their values are kept, even with `replace_existing` |
| `staff_metadata`, `both` | Every column |

The default is `user_metadata`, except for chunked uploads (`/api/v1/chunked-upload/`), where it is `both`. The server
narrows the value with `_effective_import_type`: anyone outside the staff side of the table's job, and any value other
than the three above, gets `user_metadata`. The same applies to `async-import/sdrf_file/`, `async-import/excel_file/`
and chunked uploads.

## Background tasks

Exports and large imports run as background tasks. The request answers with a `task_id`; the task is read at
`/api/v1/async-tasks/<id>/` until its `status` is `SUCCESS` or `FAILURE`, and `download_url/` gives a signed link to
the file it produced, valid for 10 minutes. From `async_files.py`:

```python
queued = user.post(api_url + "async-export/excel_template/", json={
    "metadata_table_id": table["id"], "metadata_column_ids": [column["id"] for column in table["columns"]],
    "sample_number": table["sample_count"], "include_pools": True, "export_format": "excel"}, timeout=30)
task_id = queued.json()["task_id"]
while (task := user.get(api_url + f"async-tasks/{task_id}/", timeout=30).json())["status"] not in ("SUCCESS", "FAILURE"):
    time.sleep(1)
link = user.get(api_url + f"async-tasks/{task_id}/download_url/", timeout=30).json()["download_url"]
```

`async-export/sdrf_file/` exports an SDRF file the same way, and `async-import/excel_file/` imports an Excel file sent
as a form upload with `metadata_table_id`.

An SDRF export, `async-export/sdrf_file/`, `async-export/multiple_sdrf_files/` or
`metadata-management/export_sdrf_file/`, names the application that produced it when sent
`"include_annotation_tool": true`. Every row then gets `annotation_tool` in `comment[sdrf annotation tool]`, or
`cupcake v<version>` without it, where the version is the backend's `CUPCAKE_VERSION`. `annotation_tool` must match
`^[\w-]+ v[\d.]+[\w.-]*$`, the SDRF specification's pattern, or the request is answered 400. The apps send their own
name, such as `cupcake-ios v1.4.0`. An existing `comment[sdrf annotation tool]` column, or the older
`comment[tool metadata]`, is replaced by a single column; otherwise the column goes before the first `factor value[...]`
column. `_with_annotation_tool` in `ccv/utils.py` does this.

## The schema

The backend serves its OpenAPI schema at `/api/schema/` and Swagger at `/api/docs/` to signed-in users. Each backend
release attaches the schema as `openapi.yaml`, exported by the `openapi` job of `publish-images.yml`:

```bash
ENABLE_CUPCAKE_MINT_CHOCOLATE=True poetry run python manage.py spectacular --file openapi.yaml \
  --settings=cupcake_vanilla.settings_test --validate
```

The manual's workflow, run on each push to `main` and daily at 03:30 UTC, downloads it from the newest release and builds the API reference with
`python -m manual --app developer --openapi openapi.yaml`. Without `--openapi`, the API reference page says the
build had no schema. `ccc.tests.test_openapi_schema` checks that every action is
described, and the client tests' `test_api.py` checks real answers against the schema.
