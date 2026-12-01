Title: Testing with a spreadsheet editor
Order: 08
Summary: The Excel export and import tests, with Collabora Online for editing a workbook in a browser.

`test_excel_round_trip.py` exports a table as an Excel workbook, changes it with openpyxl and imports it.
`test_gui_steps_excel.py` does the same through the apps and edits the workbook in Collabora Online, taking the
manual's screenshots of the spreadsheet.

Collabora and a small WOPI host for its files run from `office-compose.yml` in `provision/client-tests`:

```bash
docker compose -f office-compose.yml up -d
curl -s -o /dev/null -w "%{http_code}\n" http://localhost:9980/hosting/discovery
```

The editor is opened at `http://localhost:8765`, the WOPI host, which Collabora allows to frame it. Without the
containers, `test_gui_steps_excel.py` is skipped. From a run on an appliance:

```bash
poetry run pytest -q -rfEs test_gui_steps_excel.py test_excel_round_trip.py
```

```text
3 passed in 59.71s
```

The tests make favourites at each level, each shown by a name other than its value, and check that a choice made by
its name is imported as its value:

| Level | Shown as | Value |
|---|---|---|
| Personal | `[id] human[*]` | homo sapiens |
| Lab group | `[id] mouse[**]` | mus musculus |
| Global | `[id] rat[***]` | rattus norvegicus |

The workbook's dropdown choices are on a very hidden sheet, `options`; each dropdown refers to its range.

Stop the containers with `docker compose -f office-compose.yml down`.
