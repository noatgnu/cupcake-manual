Title: Desktop app: reference data
Order: 15
Summary: Loading SDRF schemas, column templates and ontologies into the desktop app from Management, Database Setup.
Apps: desktop

The metadata tables of Cupcake Vanilla check their values against SDRF schemas, build their columns from column
templates, and suggest terms from ontologies. The desktop app loads all three from **Management -> Database Setup**.

![](shot:cupcake-vanilla-wails-launcher/management-01-overview)

The top of the window counts what is already loaded, with the number of terms in each ontology. Below it are the
commands that load more:

- **SDRF Schema Synchronization** brings in the SDRF schemas.
- **Column Template Provisioning** creates the column templates from those schemas.
- **Ontology Initialization** loads the ontology terms: diseases, anatomy, species, cell types, chemicals, mass
  spectrometry terms and modifications.
- **Import Pre-built Database** replaces the whole database with a ready-made SQLite file. The backend stops while the
  file is copied in and starts again afterwards.

Choose **Run** to start a command. Each takes from a few seconds to a few minutes.

## Choosing what to load

The settings button next to a command shows its options. For **Ontology Initialization**:

- **Source**: a **Prebuilt snapshot** loads in seconds. The **Original sources** give the newest terms and the full
  hierarchies, but can take a long time.
- **Load All Terms**, or a **Term Limit** for each ontology.
- **Ontology Types**: only the ontologies picked, or all of them when none is picked.

![](shot:cupcake-vanilla-wails-launcher/management-02-ontology-options)

## Following a command

The **Output** below the commands follows a command as it runs, with its progress, and says when it has finished.
**Clear** empties it.

![](shot:cupcake-vanilla-wails-launcher/management-03-output)
