Title: The Excel add-in
Order: 08
Summary: The Cupcake Vanilla add-in for Excel: what it holds, how it is run, tested and published.

The add-in is the Angular project `cupcake-excel-addin` in cupcake-vanilla-ng, built on `cupcake-core` and
`cupcake-vanilla`. It opens as a task pane in Excel and works on metadata tables in the workbook: signing in, browsing
tables, importing and exporting them, editing columns and values with ontology search, pools, favourites,
autofill, validation and sync. Its screens are in `projects/cupcake-excel-addin/src/app/components`.

## Running it

From the top of cupcake-vanilla-ng:

| Script | Does |
|---|---|
| `npm run excel:generate-certs` | Installs a local development certificate for serving the task pane over HTTPS |
| `npm run excel:start` | Builds the libraries and serves the add-in on port 3000 |
| `npm run excel:sideload` | Opens Excel with the add-in from `manifest.xml` |
| `npm run excel:stop` | Stops the sideloaded add-in |
| `npm run excel:validate-manifest` | Checks `manifest.xml` |
| `npm run excel:test` | The add-in's Playwright tests in `projects/cupcake-excel-addin/e2e` |

`projects/cupcake-excel-addin/.env.example` lists its settings: the certificate's files, the default cloud and local
API addresses, and which of the two it connects to first. The addresses can be changed in the add-in.

## CI and publishing

| Workflow | Does |
|---|---|
| `excel-addin-test.yml` | Type-checks the add-in, runs its unit tests, builds it for production and validates `manifest.xml` |
| `deploy-pages.yml` | Builds it with the base `/cupcake-vanilla-ng/excel-addin/` and publishes it to GitHub Pages with `manifest.prod.xml` |

`manifest.prod.xml` points Excel at the published add-in, `https://noatgnu.github.io/cupcake-vanilla-ng/excel-addin/`.
The tooling for sideloading pulls in `keytar`, a native module; the image builds of Cupcake Vanilla install the tools
to compile it.
