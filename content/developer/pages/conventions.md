Title: Conventions
Order: 04
Summary: The rules the code, tests and documentation of every repository follow.

## Code

- Docstrings describe what a function or class does. Code has no comments, except where one says something the code
  cannot.
- Imports are at the top of the file, never inside a function.
- Documentation says what things are and do, never why: no history, no reasons, no "so that".
- Lists from the API are paginated with `limit` and `offset`, never `page_size`; the frontend asks for at most 10.
- Permission and visibility rules are not merged or changed without the maintainer. A gap found in them is reported.
- A change leaves every test passing, and comes with tests for what it changes.

## Backend

- Python is run with Poetry: `poetry run python manage.py ...`.
- Models, serializers and viewsets keep their docstrings and OpenAPI schemas up to date; `ccc.tests.test_openapi_schema`
  checks the schema and `test_api.py` in the client tests checks answers against it.
- The pre-commit hooks pass: `poetry run pre-commit run --files <changed files>`.

## Frontend

- The latest Angular syntax: standalone components, signals and `computed`, `@if` and `@for`. The apps are zoneless.
- New components, services and the like are made with `ng generate`, with their spec files.
- Everything that talks to the backend is in a library. The apps hold only what is their own.
- Field names are camelCase in TypeScript. `BaseApiService` in `cupcake-core` turns request bodies into snake_case and
  answers into camelCase; services and models use the camelCase names.
- Notifications to the user are toasts from `ToastService`.
- Screens are compact: Cupcake is also a desktop app.
- In the desktop apps, the frontend's log goes to the backend's log file; the web apps keep the browser's console.

## Releases and dependencies

- npm packages are published by the maintainer by hand. The apps are moved to a new version after it is on npm.
- Lockfiles are written with npm 10.9.8.

## Manuals

- Every user action in Cupcake and Cupcake Vanilla has a step-by-step GUI test whose screenshots illustrate it in the
  user manual.
- No em dashes. Steps are numbered; a screenshot inside a step is indented by four spaces.
- No private details: host names, addresses, tailnet names, emails and passwords are replaced, in text and in
  screenshots.
