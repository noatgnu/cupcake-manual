Title: The metadata model
Order: 05a
Summary: How a metadata table, its columns, its samples' values and its pools are stored, and the templates, schemas, favourites and vocabularies around them.

The models are in `ccv/models.py` of the backend. A metadata table is an SDRF file kept as rows in the database:
one table, its columns, one value per sample per column, and its pools.

## Tables and the samples' values

| Model | Holds |
|---|---|
| `MetadataTable` | The table's name, `sample_count`, owner, lab group, visibility and share token |
| `MetadataColumn` | One SDRF column: `name` is the whole header, `type` the part before the bracket, `value` the value most samples have, and `modifiers` the samples with another value |
| `SamplePool` | A pool of the table's samples, written as extra rows of the SDRF file |

A column's value for sample *n* is the value of the modifier whose `samples` include *n*, or the column's `value`.
`samples` is a list of 1-based sample numbers and ranges, such as `2,4,7-9`. Importing the client tests' example SDRF
(`provision/client-tests/examples/PXD019185_PXD018883.sdrf.tsv`, 13 samples) with `import_sdrf_data_bulk` gives:

| `name` | `type` | `value` | `modifiers` |
|---|---|---|---|
| `source name` | `source_name` | `D-HEp3 #1` | `[{"samples": "2", "value": "D-HEp3 #2"}, {"samples": "3", "value": "T-HEp3 #1"}, ...]` |
| `characteristics[biological replicate]` | `characteristics` | `1` | `[{"samples": "2,4,7,11", "value": "2"}, {"samples": "5,8,12", "value": "3"}]` |
| `characteristics[organism]` | `characteristics` | `homo sapiens` | `[]` |
| `characteristics[organism part]` | `characteristics` | `NT=head and neck;AC=MA:0000006` | `[]` |

`MetadataColumn._parse_sample_indices_from_modifier_string` and `_format_sample_indices_to_string` read and write
`samples`. Changing the number of samples goes through `MetadataTable.apply_sample_count_change`; removing samples
through `remove_samples`, which numbers the remaining samples in order with `_renumber_samples` and drops the removed
samples from every modifier and pool. `batch_change_sample_indices` moves samples to new numbers.

A column also carries how it is edited: `ontology_type` names the vocabulary its values come from, `mandatory`,
`hidden`, `readonly`, `not_applicable` and `not_available`, and `staff_only` for the columns the core facility fills in.
`MetadataColumn` and `SamplePool` keep their history with django-simple-history (`history`).

In a job's table, everyone on the job sees every column, but only the staff side can change a `staff_only` column: site
staff, the job's assigned staff, and members of the job's lab group. `_can_edit_job_staff_only_columns(user, job)` in
`ccv/permissions.py` holds that rule, and the column checks, the bulk actions (`bulk_update_staff_only`,
`bulk_delete_columns`), imports and the job's own `can_edit_staff_only_columns` field all use it. Outside a job,
`staff_only` changes nothing.

A table created from a template copies each column's `staff_only`. An import with `replace_existing` deletes and
recreates columns, and puts `staff_only` back on the columns of the same name (`_restore_staff_only_flag` in
`ccv/tasks/import_utils.py`).

## Pools

| Field | Holds |
|---|---|
| `pooled_only_samples` | Samples that exist only in the pool, and are left out of the SDRF file's own rows |
| `pooled_and_independent_samples` | Samples that are in the pool and also have their own row |
| `template_sample` | The sample whose values a new pool copies |
| `is_reference` | A reference pool for channel normalisation, written with `SN=` in the SDRF file |
| `metadata_columns` | The pool's own columns, with the values of the pool's row |

## Where a table belongs

`MetadataTable` has a generic link, `content_type` and `object_id`, and `source_app` names the app that made it.
`InstrumentJob.metadata_table` is the table of a job submission; `Instrument.metadata_table` and
`StoredReagent.metadata_table` (`ccm/models.py`) hold the metadata of an instrument and of a stored reagent.

## Templates and schemas

| Model | Holds |
|---|---|
| `Schema` | A YAML file of SDRF columns, such as the built-in templates, loaded with `sync_schemas`; `extends`, `layer`, `requires` and `excludes` say how schemas combine |
| `MetadataColumnTemplate` | A reusable column: its name and type, default value, vocabulary and filters, Excel validation and who it is shared with |
| `MetadataTableTemplate` | A list of columns to start a table from |

`MetadataTableTemplate.create_table_from_template` makes a table from a template, and `create_table_from_schemas` from
schemas, taking each column's settings from its column template.

## Favourites

`FavouriteMetadataOption` is a value kept for a column, by its `name` and `type` or `column_template`, with a
`display_value` shown in its place. It is personal (`user`), for a lab group (`lab_group`) or for everyone
(`is_global`). The Excel export offers the favourites of the lab groups chosen in the export as dropdown choices.

## Vocabularies

[Ontologies and vocabularies]({filename}vocabularies.md) has the details.

A column's `ontology_type` is the key of a `Vocabulary`. Its `provider` is `builtin`, `addon`, `custom` or `plugin`.
Built-in vocabularies keep their terms in their own models, such as `NCBITaxonomy`, `Unimod` and `PSIMSOntology`;
the others keep them in `VocabularyTerm` (`storage` is `terms`). `ccv/ontology_registry.py` maps each key to its
model and searches it for suggestions (`MetadataColumn.get_ontology_suggestions`). `ccv/vocabularies/` reads custom
vocabularies from OBO, OWL, CSV and TSV files, and `ccv/external_vocabularies/` keeps a local cache of vocabularies from
external platforms, searched like the local ones.
