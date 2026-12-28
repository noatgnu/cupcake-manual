Title: The backend
Order: 05
Summary: How the Django backend is laid out, and where an endpoint, a background job and a permission go.

## Layout

Each app (`ccc`, `ccv`, `ccm`, `ccmc`, `ccsc`, `ccrv`) has `models.py`, `serializers.py`, `viewsets.py`, `urls.py`,
`permissions.py`, `tasks/` for background jobs, `management/commands/` and `tests/`. The project, `cupcake_vanilla`,
has the settings:

| Settings | For |
|---|---|
| `settings.py` | A server, with PostgreSQL and Redis from environment variables |
| `settings_test.py` | The tests: `--settings=cupcake_vanilla.settings_test` |
| `settings_wails.py` | The desktop apps and local runs, with SQLite in `WAILS_APP_DATA` |

## Resources and access

Tables, templates, annotations and the like extend `AbstractResource` in `ccc/models.py`: an `owner`, a `lab_group`,
a `visibility` of `private`, `group` or `public`, and `is_active` and `is_locked`. A model answers who may see or
change it with `can_view(user)` and `can_edit(user)`; viewsets and permission classes in each app's
`permissions.py` call them.

A job adds its own rule once it leaves draft. Site staff, the job's assigned staff and members of its lab group work on
it: they can view and edit the job, edit its metadata table (`_can_edit_job_table`, which `MetadataTable.can_edit` falls
back on), post staff notes, and complete or cancel it. The submitter keeps their own access. All of these call
`_can_edit_job_staff_only_columns` in `ccv/permissions.py`, so a change to who counts as a job's staff is made there
once.

## An endpoint

An action on a viewset, with a request serializer, its OpenAPI schema and a permission check. From
`MetadataTableViewSet` in `ccv/viewsets.py`:

```python
@extend_schema(
    tags=["metadata-tables"],
    request=RemoveSamplesSerializer,
    responses={200: SamplesRemovedSerializer, 400: ErrorOrFieldErrors, 403: ErrorSerializer},
)
@action(detail=True, methods=["post"])
def remove_samples(self, request, pk=None):
    """Remove the chosen samples from the table, numbering the remaining ones in their current order."""
    metadata_table = self.get_object()
    if not metadata_table.can_edit(request.user):
        raise PermissionDenied("You don't have permission to edit this metadata table")
    serializer = RemoveSamplesSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
```

The work is a method of the model, `MetadataTable.remove_samples`, and the tests are in
`ccv/tests/test_remove_samples.py`.

## A background job

Long work runs in an RQ worker. The view records an `AsyncTaskStatus` and queues the job with its id; the job
reports its progress and result there, and the frontend follows it at `/api/v1/async-tasks/`. From
`ccv/async_views.py`:

```python
task = AsyncTaskStatus.objects.create(
    task_type="EXPORT_EXCEL",
    user=request.user,
    metadata_table=metadata_table,
    parameters={
        "metadata_column_ids": data.get("metadata_column_ids"),
        "include_pools": data.get("include_pools", True),
    },
)
job = export_excel_template_task.delay(
    metadata_table_id=metadata_table.id,
    user_id=request.user.id,
    metadata_column_ids=data.get("metadata_column_ids"),
    include_pools=data.get("include_pools", True),
    lab_group_ids=data.get("lab_group_ids"),
    task_id=str(task.id),
)
```

The job itself is a function with `@job("default", timeout=3600)` in `ccv/tasks/export_tasks.py`. Workers run with
`python manage.py rqworker default high low`.

## Repeated requests

A POST with an `Idempotency-Key` header is answered once. `IdempotencyKeyMiddleware` in `ccc/idempotency/middleware.py`
stores the first answer for the user and key; the same request again gets that answer back with the
`Idempotent-Replayed` header, and a request that comes while the first is still running gets a 409. The native apps
send their outbox entry's ID as the key; see [The Apple and Android apps]({filename}native.md).

Stored answers are kept for `IDEMPOTENCY_RETENTION_DAYS` days, 365 by default, and an unfinished one for a day. The
middleware queues one prune a day on the `default` queue; `prune_idempotent_requests` runs it by hand, with `--days`
and `--dry-run`. The tests are `ccc/tests/test_idempotency.py` and `ccc/tests/test_idempotency_pruning.py`.

## Backup replay requests

A notebook backup restored into an account other than the one that made it replays its changes only after a staff
member approves. `SiteConfig.backup_cross_account_replay` is `blocked`, the default, or `admin_approval`. With
approval on, the app creates a `BackupReplayRequest` at `/api/v1/backup-replay-requests/` listing the operations; a
staff member approves or denies it, an approval lasts seven days, and the app marks it used once replayed:

| Action | Path | Who |
|---|---|---|
| Ask | `POST /api/v1/backup-replay-requests/` | The account the backup is restored into |
| Approve, deny | `POST /api/v1/backup-replay-requests/{id}/approve/`, `.../deny/` | Staff |
| Mark used | `POST /api/v1/backup-replay-requests/{id}/mark-used/` | The account that asked |

The requests are in `ccc/backup_replay/`; the tests are `ccc/tests/test_backup_replay_requests.py`.

## Schema and data commands

| Command | Loads |
|---|---|
| `sync_schemas` | The built-in SDRF schemas from sdrf-pipelines, with their files in media |
| `load_column_templates` | The column templates of every schema |
| `load_ontologies`, `load_species`, `load_tissue` and others | Ontology and vocabulary tables |
