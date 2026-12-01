Title: Testing on a local stack
Order: 07
Summary: Running the backend, a worker, Redis and both apps on one machine for the client tests.

When no instance or appliance is free, the client tests run against a local stack: the backend on SQLite, an RQ
worker, Redis, and both apps served by nginx. The screens only an appliance has are skipped.

## Backend

A settings module on top of the desktop app's settings, which use SQLite, with the messaging app's API on and the
host name nginx uses:

```python
from cupcake_vanilla.settings_wails import *  # noqa: F401,F403

ALLOWED_HOSTS = ALLOWED_HOSTS + ["host.docker.internal"]  # noqa: F405

ENABLE_CUPCAKE_MINT_CHOCOLATE = True
```

With that file in a folder `settings/` and the data in `data/`, from `cupcake_vanilla`:

```bash
docker run -d --name localstack-redis -p 127.0.0.1:16380:6379 redis:7-alpine
export PYTHONPATH=settings DJANGO_SETTINGS_MODULE=settings_localstack WAILS_APP_DATA=data
export REDIS_HOST=127.0.0.1 REDIS_PORT=16380
poetry run python manage.py migrate --noinput
DJANGO_SUPERUSER_PASSWORD=<password> poetry run python manage.py createsuperuser --noinput --username admin \
    --email admin@example.org
poetry run python manage.py sync_schemas
poetry run python manage.py load_column_templates
poetry run uvicorn cupcake_vanilla.asgi:application --host 127.0.0.1 --port 18766
poetry run python manage.py rqworker default high low
```

The last two run side by side. `load_column_templates` loads 1113 column templates from the 22 schemas.

## Apps

Both apps are built with their `appliance` configuration, which calls the API by a relative path, and served by
nginx, one container each. Cupcake Vanilla on port 4302:

```nginx
map $http_upgrade $connection_upgrade { default upgrade; '' close; }
server {
    listen 4302;
    client_max_body_size 2G;
    root /usr/share/nginx/html;
    location /api/ {
        proxy_pass http://host.docker.internal:18766;
        proxy_set_header Host $http_host;
        proxy_read_timeout 300s;
    }
    location /ws/ {
        proxy_pass http://host.docker.internal:18766;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection $connection_upgrade;
        proxy_set_header Host $http_host;
    }
    location /internal/media/ {
        internal;
        alias /media/;
    }
    location / {
        try_files $uri $uri/ /index.html;
    }
}
```

```bash
npx ng build cupcake-vanilla-ng --configuration=appliance --base-href / --output-path vanilla-local
docker run -d --name vanilla-local-frontend -p 127.0.0.1:4302:4302 -v $PWD/local-vanilla.conf:/etc/nginx/conf.d/default.conf:ro \
    -v $PWD/vanilla-local/browser:/usr/share/nginx/html:ro -v <data>/cupcake-vanilla/media:/media:ro nginx:1.31.9-alpine
```

Cupcake is the same on port 4301, built with `npx ng build --configuration=appliance` in `cupcake-webgui`.

| Without | Fails |
|---|---|
| `ENABLE_CUPCAKE_MINT_CHOCOLATE = True` | Creating a message thread: 404 |
| The column templates | The column template steps |
| `/internal/media/` | Downloads: the backend hands files to nginx with `X-Accel-Redirect` |
| `Host $http_host` | Download links, which are built from the host name and its port |

An edited nginx file is only read by a new container: `sed -i` replaces the file, and a container keeps the old one.

## Running the tests

```bash
CUPCAKE_APPLIANCE=0 CUPCAKE_HOST=localhost CUPCAKE_VANILLA_URL=http://localhost:4302/ CUPCAKE_URL=http://localhost:4301/ \
CUPCAKE_USERNAME=admin CUPCAKE_PASSWORD=<password> CUPCAKE_ALLOW_WRITES=1 CUPCAKE_SCREENSHOTS_DIR=/tmp/local-run \
poetry run pytest -q -rfEs test_gui.py test_gui_steps*.py
```
