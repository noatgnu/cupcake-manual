Title: Ontologies and vocabularies
Order: 05a1
Summary: Where a column's suggested values come from: the vocabulary table, the built-in ontologies, custom, add-on and plugin vocabularies, live search, and the API and library code for each.

A column's `ontology_type` is the key of a row in the `Vocabulary` table (`ccv/models.py`), and the column's values are
suggested and checked from that vocabulary's terms. Every vocabulary has a row, built-in ones too; the terms are kept
either in the built-in ontology's own model or in `VocabularyTerm`.

## Kinds of vocabulary

| `provider` | Terms kept in | Key | Comes from |
|---|---|---|---|
| `builtin` | Its own model, such as `NCBITaxonomy`, `MondoDisease`, `Unimod` | `ncbi_taxonomy`, `mondo`, `unimod`, ... | `load_ontologies` and the other `load_*` commands |
| `addon` | `VocabularyTerm` | Set by the add-on, such as `protocols_io_reagent` | An installed add-on package, such as `packages/cupcake-protocols-io` |
| `custom` | `VocabularyTerm` | `custom.<slug>` | Made by users, and filled by importing a file or adding terms |
| `plugin` | `VocabularyTerm`, or searched live at the plugin | `plugin.<plugin>.<key>` | A plugin's manifest |

A vocabulary is shown to users when `approved` is true and its `status` is not `disabled`. `status` is `loading`
while its terms are being loaded and `unavailable` when its source cannot be reached. `source_version` links to
`DataSourceVersion`, the version of the file a built-in ontology was loaded from.

## The registry

`ccv/ontology_registry.py` holds an `OntologyDescriptor` for each of the 14 built-in ontologies: its model, the
fields it is searched by, and how a term becomes a suggestion (`id`, `value`, `display_name`, `description`,
`full_data`). `registry.get(key)` gives the built-in descriptor, or builds one from the `Vocabulary` row for a
vocabulary kept in `VocabularyTerm`. `registry.get_suggestions(key, search_term, limit, search_type, custom_filters)`
searches it, and `registry.choices()` lists the vocabularies users can see.

`SdrfMapping` maps an SDRF schema's ontology short name to a key, for example `ncbitaxon` to `ncbi_taxonomy` and
`species`, and `mondo` to `mondo` and `human_disease`; `get_sdrf_mappings(name)` returns them. A column's
`custom_ontology_filters` narrows its search, for example to the instrument terms of PSI-MS.

## Loading the built-in ontologies

```bash
poetry run python manage.py load_ontologies --ontology all
poetry run python manage.py load_ontologies --ontology chebi --chebi-filter proteomics
```

`--ontology` is `all`, `mondo`, `uberon`, `ncbi`, `chebi`, `psims`, `cell`, `bto` or `doid`; `--skip-large` leaves out
NCBI Taxonomy and ChEBI, and `--limit` loads only the first terms. `load_species`, `load_tissue`,
`load_human_disease`, `load_subcellular_location`, `load_ms_mod` and `load_ms_term` load the smaller ones.
`load_external_vocabulary <source key>` loads every term of an add-on vocabulary into `VocabularyTerm`.

## Custom vocabularies

`ccv/vocabularies/` holds them. `importers.py` reads OBO and OWL with pronto, and CSV and TSV with the csv module;
`store.py` writes the terms in batches of 1000. `access.py` decides who manages them: a lab group's vocabularies
are managed by the group's managers (`LabGroup.can_manage`), and vocabularies of no lab group by staff.

In a job's metadata table, the vocabularies of the lab group the job is assigned to can be used by anyone who can
open that table, the submitter included; `VocabularyService.getOntologyTypeChoices(metadataTable)` lists them.

## Add-on and plugin vocabularies

An add-on adds its `Vocabulary` rows in a migration, with `live_search_adapter` naming a subclass of
`ExternalVocabularySource` (`ccv/external_vocabularies/base.py`), such as
`cupcake_protocols_io.external_vocabularies.ProtocolsIOReagentSource`. The subclass searches the platform
(`search`) and can load every term (`load_all`).

A plugin lists its vocabularies under `vocabularies` in its manifest. `ccv/vocabularies/plugins.py` adds a row for
each when the plugin is saved, with `approved` false until staff approve it with
`POST /api/v1/vocabularies/<key>/approve/`. The plugin sends its terms with its plugin token to
`/api/v1/plugin-vocabularies/<key>/terms/` and then `/finish/`, or is searched live at its registered address
(`ccv/vocabularies/plugin_search.py`). `plugins/templates/vocabulary/` in the backend is a plugin template that does
this, tested by `ccv/tests/test_vocabulary_plugin_template.py` in its own CI job.

## Live search

For a vocabulary with a `live_search_adapter`, a suggestion request answers from the terms already cached in
`VocabularyTerm` and, with `request_refresh`, queues `refresh_external_vocabulary_task` on the `high` queue to search
the platform. The answer says whether a search is pending. When the task has stored the new terms, it notifies each
user who was waiting; `OntologySearchService.vocabularyUpdates()` receives that notification and the editor asks
again. A term searched within `EXTERNAL_VOCABULARY_SEARCH_TTL` seconds (default a day) is not searched again, and a
failed search is retried after `EXTERNAL_VOCABULARY_FAILURE_TTL` seconds (default 5 minutes).

## API

| Endpoint | Does |
|---|---|
| `GET /api/v1/ontology/search/suggest/?q=&type=&match=&limit=` | Suggestions from one vocabulary, or from all of them; `metadata_table` adds the vocabularies of that table's job |
| `GET /api/v1/metadata-columns/ontology_suggestions/?column_id=&search=&search_type=&limit=` | Suggestions for a column, with its filters |
| `GET /api/v1/column-templates/ontology_suggestions/` | Suggestions for a column template |
| `GET /api/v1/ontology/<ontology>/` | Browsing a built-in ontology, such as `ncbi-taxonomy`, `mondo-diseases`, `psims` |
| `/api/v1/vocabularies/` | Listing, making, changing, approving and importing vocabularies (`import_preview/`, `import/`) |
| `/api/v1/vocabulary-terms/` | The terms of custom vocabularies |
| `/api/v1/plugin-vocabularies/` | A plugin's own vocabularies, with its plugin token |

## In the libraries and apps

`cupcake-vanilla` has `OntologySearchService` (suggestions and live search updates) and `VocabularyService`
(vocabularies and terms). The value editor (`metadata-value-edit-modal`) and the column template editor search with
them, and `vocabulary-manager` with its modals is the Vocabularies page of both apps.

## Tests

In the backend, `ccv/tests/test_vocabulary_api.py`, `test_custom_vocabularies.py`, `test_external_vocabularies.py`
and `test_plugin_vocabularies.py` cover the API, imports, access and live search, and
`test_vocabulary_plugin_template.py` the plugin template. The client tests' `test_vocabularies.py` runs as a lab
group manager, a member and an outsider: the manager makes a lab group vocabulary and imports a generated OBO file,
the member uses it in a column, the outsider can neither see nor use it, and staff make a global vocabulary.
`CUPCAKE_VOCABULARY_TERMS` sets how many terms are imported (default 20000).
