mkdocs-decision-records
===

<p align="center">
	<img width="600" src="https://raw.githubusercontent.com/timo-reymann/mkdocs-decision-records/main/.github/images/demo.png">
</p>

[![Standard Readme Style](https://img.shields.io/badge/readme%20style-standard-brightgreen.svg?style=flat-square)](https://github.com/RichardLitt/standard-readme)
[![PyPI version](https://badge.fury.io/py/mkdocs-decision-records.svg)](https://pypi.org/project/mkdocs-decision-records)
[![PyPI - Downloads](https://img.shields.io/pypi/dm/mkdocs-decision-records)](https://pypi.org/project/mkdocs-decision-records)
[![LICENSE](https://img.shields.io/github/license/timo-reymann/mkdocs-decision-records)](https://github.com/timo-reymann/mkdocs-decision-records/blob/main/LICENSE)
[![CircleCI](https://circleci.com/gh/timo-reymann/mkdocs-decision-records.svg?style=shield)](https://app.circleci.com/pipelines/github/timo-reymann/mkdocs-decision-records)
[![codecov](https://codecov.io/gh/timo-reymann/mkdocs-decision-records/graph/badge.svg?token=EVgb1KIcjC)](https://codecov.io/gh/timo-reymann/mkdocs-decision-records)
[![Quality Gate Status](https://sonarcloud.io/api/project_badges/measure?project=timo-reymann_mkdocs-decision-records&metric=alert_status)](https://sonarcloud.io/summary/new_code?id=timo-reymann_mkdocs-decision-records)
[![Code Smells](https://sonarcloud.io/api/project_badges/measure?project=timo-reymann_mkdocs-decision-records&metric=code_smells)](https://sonarcloud.io/summary/new_code?id=timo-reymann_mkdocs-decision-records)
[![Maintainability Rating](https://sonarcloud.io/api/project_badges/measure?project=timo-reymann_mkdocs-decision-records&metric=sqale_rating)](https://sonarcloud.io/summary/new_code?id=timo-reymann_mkdocs-decision-records)
[![Security Rating](https://sonarcloud.io/api/project_badges/measure?project=timo-reymann_mkdocs-decision-records&metric=security_rating)](https://sonarcloud.io/summary/new_code?id=timo-reymann_mkdocs-decision-records)
[![Renovate](https://img.shields.io/badge/renovate-enabled-green?logo=data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAzNjkgMzY5Ij48Y2lyY2xlIGN4PSIxODkuOSIgY3k9IjE5MC4yIiByPSIxODQuNSIgZmlsbD0iI2ZmZTQyZSIgdHJhbnNmb3JtPSJ0cmFuc2xhdGUoLTUgLTYpIi8+PHBhdGggZmlsbD0iIzhiYjViNSIgZD0iTTI1MSAyNTZsLTM4LTM4YTE3IDE3IDAgMDEwLTI0bDU2LTU2YzItMiAyLTYgMC03bC0yMC0yMWE1IDUgMCAwMC03IDBsLTEzIDEyLTktOCAxMy0xM2ExNyAxNyAwIDAxMjQgMGwyMSAyMWM3IDcgNyAxNyAwIDI0bC01NiA1N2E1IDUgMCAwMDAgN2wzOCAzOHoiLz48cGF0aCBmaWxsPSIjZDk1NjEyIiBkPSJNMzAwIDI4OGwtOCA4Yy00IDQtMTEgNC0xNiAwbC00Ni00NmMtNS01LTUtMTIgMC0xNmw4LThjNC00IDExLTQgMTUgMGw0NyA0N2M0IDQgNCAxMSAwIDE1eiIvPjxwYXRoIGZpbGw9IiMyNGJmYmUiIGQ9Ik04MSAxODVsMTgtMTggMTggMTgtMTggMTh6Ii8+PHBhdGggZmlsbD0iIzI1YzRjMyIgZD0iTTIyMCAxMDBsMjMgMjNjNCA0IDQgMTEgMCAxNkwxNDIgMjQwYy00IDQtMTEgNC0xNSAwbC0yNC0yNGMtNC00LTQtMTEgMC0xNWwxMDEtMTAxYzUtNSAxMi01IDE2IDB6Ii8+PHBhdGggZmlsbD0iIzFkZGVkZCIgZD0iTTk5IDE2N2wxOC0xOCAxOCAxOC0xOCAxOHoiLz48cGF0aCBmaWxsPSIjMDBhZmIzIiBkPSJNMjMwIDExMGwxMyAxM2M0IDQgNCAxMSAwIDE2TDE0MiAyNDBjLTQgNC0xMSA0LTE1IDBsLTEzLTEzYzQgNCAxMSA0IDE1IDBsMTAxLTEwMWM1LTUgNS0xMSAwLTE2eiIvPjxwYXRoIGZpbGw9IiMyNGJmYmUiIGQ9Ik0xMTYgMTQ5bDE4LTE4IDE4IDE4LTE4IDE4eiIvPjxwYXRoIGZpbGw9IiMxZGRlZGQiIGQ9Ik0xMzQgMTMxbDE4LTE4IDE4IDE4LTE4IDE4eiIvPjxwYXRoIGZpbGw9IiMxYmNmY2UiIGQ9Ik0xNTIgMTEzbDE4LTE4IDE4IDE4LTE4IDE4eiIvPjxwYXRoIGZpbGw9IiMyNGJmYmUiIGQ9Ik0xNzAgOTVsMTgtMTggMTggMTgtMTggMTh6Ii8+PHBhdGggZmlsbD0iIzFiY2ZjZSIgZD0iTTYzIDE2N2wxOC0xOCAxOCAxOC0xOCAxOHpNOTggMTMxbDE4LTE4IDE4IDE4LTE4IDE4eiIvPjxwYXRoIGZpbGw9IiMzNGVkZWIiIGQ9Ik0xMzQgOTVsMTgtMTggMTggMTgtMTggMTh6Ii8+PHBhdGggZmlsbD0iIzFiY2ZjZSIgZD0iTTE1MyA3OGwxOC0xOCAxOCAxOC0xOCAxOHoiLz48cGF0aCBmaWxsPSIjMzRlZGViIiBkPSJNODAgMTEzbDE4LTE3IDE4IDE3LTE4IDE4ek0xMzUgNjBsMTgtMTggMTggMTgtMTggMTh6Ii8+PHBhdGggZmlsbD0iIzk4ZWRlYiIgZD0iTTI3IDEzMWwxOC0xOCAxOCAxOC0xOCAxOHoiLz48cGF0aCBmaWxsPSIjYjUzZTAyIiBkPSJNMjg1IDI1OGw3IDdjNCA0IDQgMTEgMCAxNWwtOCA4Yy00IDQtMTEgNC0xNiAwbC02LTdjNCA1IDExIDUgMTUgMGw4LTdjNC01IDQtMTIgMC0xNnoiLz48cGF0aCBmaWxsPSIjOThlZGViIiBkPSJNODEgNzhsMTgtMTggMTggMTgtMTggMTh6Ii8+PHBhdGggZmlsbD0iIzAwYTNhMiIgZD0iTTIzNSAxMTVsOCA4YzQgNCA0IDExIDAgMTZMMTQyIDI0MGMtNCA0LTExIDQtMTUgMGwtOS05YzUgNSAxMiA1IDE2IDBsMTAxLTEwMWM0LTQgNC0xMSAwLTE1eiIvPjxwYXRoIGZpbGw9IiMzOWQ5ZDgiIGQ9Ik0yMjggMTA4bC04LThjLTQtNS0xMS01LTE2IDBMMTAzIDIwMWMtNCA0LTQgMTEgMCAxNWw4IDhjLTQtNC00LTExIDAtMTVsMTAxLTEwMWM1LTQgMTItNCAxNiAweiIvPjxwYXRoIGZpbGw9IiNhMzM5MDQiIGQ9Ik0yOTEgMjY0bDggOGM0IDQgNCAxMSAwIDE2bC04IDdjLTQgNS0xMSA1LTE1IDBsLTktOGM1IDUgMTIgNSAxNiAwbDgtOGM0LTQgNC0xMSAwLTE1eiIvPjxwYXRoIGZpbGw9IiNlYjZlMmQiIGQ9Ik0yNjAgMjMzbC00LTRjLTYtNi0xNy02LTIzIDAtNyA3LTcgMTcgMCAyNGw0IDRjLTQtNS00LTExIDAtMTZsOC04YzQtNCAxMS00IDE1IDB6Ii8+PHBhdGggZmlsbD0iIzEzYWNiZCIgZD0iTTEzNCAyNDhjLTQgMC04LTItMTEtNWwtMjMtMjNhMTYgMTYgMCAwMTAtMjNMMjAxIDk2YTE2IDE2IDAgMDEyMiAwbDI0IDI0YzYgNiA2IDE2IDAgMjJMMTQ2IDI0M2MtMyAzLTcgNS0xMiA1em03OC0xNDdsLTQgMi0xMDEgMTAxYTYgNiAwIDAwMCA5bDIzIDIzYTYgNiAwIDAwOSAwbDEwMS0xMDFhNiA2IDAgMDAwLTlsLTI0LTIzLTQtMnoiLz48cGF0aCBmaWxsPSIjYmY0NDA0IiBkPSJNMjg0IDMwNGMtNCAwLTgtMS0xMS00bC00Ny00N2MtNi02LTYtMTYgMC0yMmw4LThjNi02IDE2LTYgMjIgMGw0NyA0NmM2IDcgNiAxNyAwIDIzbC04IDhjLTMgMy03IDQtMTEgNHptLTM5LTc2Yy0xIDAtMyAwLTQgMmwtOCA3Yy0yIDMtMiA3IDAgOWw0NyA0N2E2IDYgMCAwMDkgMGw3LThjMy0yIDMtNiAwLTlsLTQ2LTQ2Yy0yLTItMy0yLTUtMnoiLz48L3N2Zz4=)](https://renovatebot.com)

<p align="center">
    Manage decision records with mkdocs in a customizable and minimal fashion.
</p>

## Background

I love ADRs and documenting decisions in general. This plugin makes it a bit easier, enforcing basic meta information
while keeping the format open enough so you can do your thing.

## Install

1. Install `mkdocs-decision-records` from the PyPi registry using your favorite package manager
2. Configure your `mkdocs.yml`
   ```yaml
   plugins:
   - decision-records:
       # Folder where your decision records are located, defaults to adr
       decisions_folder: adr
       # Optional prefix to prepend to ticket numbers
       ticket_url_prefix: https://ticket.example.com/
       # Configure amount of required deciders
       required_deciders_count: 1
       # Configure the length of decision IDs (default: 3)
       decision_id_length: 3
        # Enable validation that IDs match the configured length (default: false)
        # When enabled, IDs that don't match the configured length will be rejected
        validate_id_length: false
        # Generate an index.md listing all decision records (default: false)
        generate_index_page: false
        # Accept MADR-style frontmatter (default: false)
        use_madr_format: false
        # Configure available stages and the badge colors
        lifecycle_stages:
          {status}: {color}
   ```
3. Create your ADRs ensuring to add the frontmatter meta data:
   ```markdown
   ---
   id: 000
   status: proposed | rejected | accepted | deprecated | … | superseded
   [superseded_by: <id it has been replaced with>]
   date: YYYY-MM-DD
   deciders:
      - decider 1
      - decider 2
   # Optional ticket
   ticket: FOO-1
   ---

   ## Context and Problem Statement

   [Describe the context and problem statement, e.g., in free form using two to three sentences. You may want to articulate the problem in form of a question.]

   ## Decision Drivers <!-- optional -->

   * [driver 1, e.g., a force, facing concern, …]
   * [driver 2, e.g., a force, facing concern, …]
   * … <!-- numbers of drivers can vary -->

   ## Considered Options

   * [option 1]
   * [option 2]
   * [option 3]

   ## Decision Outcome

   Chosen option: "[option 1]",
   because [justification. e.g., only option, which meets k.o. criterion decision driver | which resolves force force | … | comes out best (see below)].

   ## Pros and Cons of the Options <!-- optional -->

   ### [option 1]

   [example | description | pointer to more information | …] <!-- optional -->

   * Good, because [argument a]
   * Good, because [argument b]
   * Bad, because [argument c]
   * … <!-- numbers of pros and cons can vary -->

   ### [option 2]

   [example | description | pointer to more information | …] <!-- optional -->

   * Good, because [argument a]
   * Good, because [argument b]
   * Bad, because [argument c]
   * … <!-- numbers of pros and cons can vary -->

   ### [option 3]

   [example | description | pointer to more information | …] <!-- optional -->

   * Good, because [argument a]
   * Good, because [argument b]
   * Bad, because [argument c]
   * … <!-- numbers of pros and cons can vary -->

   ## Links <!-- optional -->

   * [Link type] [Link to ADR] <!-- example: Refined by [ADR-0005](0005-example.md) -->
   * … <!-- numbers of links can vary -->
   ```

## Features

- Customizable status colors and lifecycle
- Enforces information to be present for ADRs
- Allows description being kept as markdown
- Opt-in generated index page listing all decision records

## Demo

[You can find a Demo on GitHub Pages](https://timo-reymann.github.io/mkdocs-decision-records/)

## Superseding ADRs

This plugin is opinionated about using `superseded` status.

When setting the status to `superseded`, make to sure also set `superseded_by` to the ADR id it has been replaced with.

```markdown
---
# adr details
status: superseded
superseded_by: 123
---
<!-- Deprecated ADR -->
```

## Generated decision index

On every build, the plugin writes a `decision_index.json` to the root of the built site (e.g. `site/decision_index.json`).
It contains one entry per decision record (templates excluded), and can be used to build custom search or listing
features on top of the generated site.

Each entry has the shape:

```json
{
  "id": "000",
  "date": "2024-01-01",
  "title": "Example decision",
  "status": "accepted",
  "url": "adr/000-example-decision/",
  "deciders": ["Jane Doe"],
  "ticket": "FOO-123",
  "toc": "...",
  "sections": [
    { "title": "Context and Problem Statement", "text": "..." }
  ],
  "superseded_by": "001"
}
```

- `url` is the rendered page's URL, relative to the site root (join it with the site's base
  URL to get a link to the decision record)
- `deciders` and `ticket` mirror the record's frontmatter; `deciders` is `[]` and `ticket` is
  `null` when not set
- `toc` is the page's table of contents, as produced by MkDocs
- `sections` lists the page's headings with their rendered text content
- `superseded_by` is only present when `status` is `superseded`

## Generated index page

With `generate_index_page: true`, the plugin writes an `index.md` into the decisions folder (e.g.
`adr/index.md`) listing every decision record as a markdown table:

| ID   | Date       | Title                                         | Status     | Ticket                                       | Deciders         |
|------|------------|-----------------------------------------------|------------|----------------------------------------------|------------------|
| 001  | 2021-03-26 | [Mechanism to validate mjml code](001-mechanism-to-validate-mjml-code.md) | accepted   | [FOO-100](https://ticket.example.com/FOO-100) | Jane, John, Jill |

- The template record (`id: 000`) is never listed; if it is the only record, no file is written at all.
- Rows are sorted by ID in ascending numeric order.
- The title cell links to the decision record and drops the id prefix the record pages show.
- The status cell renders the configured lifecycle badge.
- The `Ticket` column only exists when `ticket_url_prefix` is configured.
- Only the first three deciders are listed; additional ones are summarized as `...`.
- While the option is enabled, an existing `index.md` in the decisions folder is overwritten.

The generated page is rendered like any other documentation page, so it works as a section landing
page for plugins that pick up a folder's `index.md`.

## MADR format support

If your decision records follow the [MADR](https://adr.github.io/madr/) template instead of the
plugin's native frontmatter, enable `use_madr_format: true`. The option changes how frontmatter is
read - every other feature (validation, metadata table, index page, `decision_index.json`, ID
logic) keeps working unchanged.

### Field mapping

| MADR frontmatter field | Plugin field  | Behavior with `use_madr_format: true`                                                                                                                              |
|------------------------|---------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `status`               | `status`      | Required. A list uses its first entry. The MADR convention `superseded by ADR-0123` (plain or as markdown link, e.g. `superseded by [ADR-0123](0123-....md)`) is normalized to `status: superseded` + `superseded_by: 123`. |
| `date`                 | `date`        | Required, `YYYY-MM-DD`.                                                                                                                                              |
| `deciders` / `decision-makers` | `deciders` | Optional. `decision-makers` (MADR 4 naming) is accepted as an alias; a plain string is wrapped into a one-element list. Feeds the metadata table, the index page and `decision_index.json`. |
| `id`                   | `id`          | Optional. Falls back to the first number in the file name (`0001-my-decision.md` → `1`, displayed padded as configured via `decision_id_length`). Without any numeric file name the regular `id: Required, but not set.` error is raised. A file name numbered `0000` does **not** become a template - mark templates with an explicit `id: 0` in frontmatter instead. |
| `ticket`               | `ticket`      | Optional. Plugin-specific, has no MADR equivalent - keep it if you use `ticket_url_prefix`.                                                                           |
| `superseded_by`        | `superseded_by` | Optional. Plugin-specific; usually not needed because the MADR `superseded by ADR-0123` status is parsed automatically. Must reference an existing record.            |

MADR-only fields without a counterpart in the internal model (`consulted`, `informed`, `type`,
`tags`) are ignored - they neither break the build nor appear in the index. The status badge honors
your `lifecycle_stages` configuration, so MADR status values beyond the built-in ones work once
configured.

Additional behavior with `use_madr_format: true`:

- **Unique effective IDs**: two records resolving to the same ID (e.g. two files both numbered
  `0001-...`) abort the build with a `Uses same id as ...` error instead of silently overwriting
  each other in the index.
- **Superseded-by link cross-check**: when the status is a markdown link
  (`superseded by [ADR-0003](0003-new.md)`), the linked file must be the record the label names.
  A mismatch (e.g. the target file overrides its `id`) aborts the build.
- **Quoted dates**: a quoted ISO date string (`date: '2024-11-08'`) is parsed into a real date
  so the metadata table and `decision_index.json` behave identically to unquoted dates.

### Example

```markdown
---
status: accepted
date: 2024-11-08
decision-makers:
  - Jane Doe
  - John Doe
---

# Use MADR 3.0.0 for decision records

## Context and Problem Statement
...
```

### Migrating existing MADR documents

1. Set `use_madr_format: true` in the plugin config.
2. Name your files with a leading number (MADR does not use numeric IDs, but this plugin's index,
   sorting and superseding logic are ID-based): `0001-my-decision.md`. Alternatively keep an
   explicit `id:` in the frontmatter - it wins over the file name.
3. Make sure `date` is an ISO date (`YYYY-MM-DD`) and `status` is a single value - the plugin
   enforces both like it does in the native format.
4. Map your status vocabulary via `lifecycle_stages` if you use values like `draft` or `complete`.

### Out of scope

- Full MADR body-section parsing (`Decision Drivers`, `Considered Options`, option comparison
  tables) - sections are only surfaced as generic page sections in `decision_index.json`.
- `consulted` / `informed` frontmatter and RACI-style deciders are not merged into `deciders`.

## Development

### Requirements

- Python 3.12+
- Poetry

### Build

````sh
poetry install
````

### Alternatives

- [mkdocs-material](https://pypi.org/project/mkdocs-material-adr/)
    - Needs to use the theme
    - ADR graph
- [mkdocs-macros-adr-summary](https://github.com/febus982/mkdocs-macros-adr-summary)
    - works entirely with macros
    - no metadata table at the top

## Contributing

I love your input! I want to make contributing to this project as easy and transparent as possible, whether it's:

- Reporting a bug
- Discussing the current state of the configuration
- Submitting a fix
- Proposing new features
- Becoming a maintainer

To get started please read the [Contribution Guidelines](./CONTRIBUTING.md).

## License
This project is licensed under the terms of the [LICENSE](./LICENSE) file.
