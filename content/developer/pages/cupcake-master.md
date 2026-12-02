Title: cupcake-master
Order: 09
Summary: How cupcake-master keeps instances: its apps, its tasks and the playbooks they run.

cupcake-master is a Django site in a private repository. It runs on the k3s node and keeps Cupcake instances on the
cluster, one namespace and Helm release each.

| App | Holds |
|---|---|
| `instances` | Instances, their configuration and domains, and the API at `/api/instances/` and `/api/domains/` |
| `provisioner` | Provisioning tasks, the RQ job that runs them, backups, quotas, logs and remote access |
| `dashboard` | The web pages |
| `service_accounts` | API tokens |
| `model_cache` | Whisper models kept for the instances |
| `notifications` | Notifications to staff and owners |

## Tasks

Every change to an instance is a `ProvisioningTask`: `provision`, `update`, `backup`, `restore`, `teardown`,
`restart`, `suspend`, `resume`, `rotate_secret_key`, `sync_schemas`, `load_column_templates`, `load_reference_data`,
`load_ontology_snapshot` and `apply_whisper_model`. `run_provisioning_task` in `provisioner/jobs.py` runs the
Ansible playbook of the task's type from `ansible/`, such as `provision.yml`, with the instance's configuration as
variables. The playbooks apply the Helm chart in `helm/cupcake`. A successful `provision` queues `sync_schemas`, and that sync
queues `load_column_templates` once it has succeeded.

## Configuration

An instance's configuration is `InstanceConfig`: the frontend, full or Cupcake Vanilla only, whether Whisper runs,
upload and time zone settings. Creating an instance with `POST /api/instances/` needs `config.frontend_variant`, `full` or
`metadata`; the other settings are optional:

```json
{"slug": "lab", "image_tag": "0.0.47", "config": {"frontend_variant": "full", "enable_whisper": true,
 "time_zone": "Europe/London"}}
```

The New Instance page offers the frontend, with the full app chosen. Changing it with `PATCH /api/instances/<instance>/config/` queues an `update` task. An
instance is changed only while it is active.

The tests:

```bash
poetry run pytest -q -p no:cacheprovider --ignore=client-tests
```
