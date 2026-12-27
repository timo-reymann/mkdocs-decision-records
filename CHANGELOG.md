## [3.4.0](https://github.com/timo-reymann/mkdocs-decision-records/compare/3.3.0...3.4.0) (2026-12-27)

### Features

* add use_madr_format option for MADR-compatible decision records ([69ab498](https://github.com/timo-reymann/mkdocs-decision-records/commit/69ab4988603c5a21614ba522675deef06ece0a03))

### Bug Fixes

* harden MADR mode per review findings ([5ad7dd3](https://github.com/timo-reymann/mkdocs-decision-records/commit/5ad7dd3f40b2374533cb4c826a7bd8bd65c47d78))

## [3.3.0](https://github.com/timo-reymann/mkdocs-decision-records/compare/3.2.0...3.3.0) (2026-12-12)

### Features

* publish releases to PyPI via trusted publishing ([50f3cbf](https://github.com/timo-reymann/mkdocs-decision-records/commit/50f3cbfd6a9b2cda1e4f74fa5158ab6edde617eb))

## [3.2.0](https://github.com/timo-reymann/mkdocs-decision-records/compare/3.1.1...3.2.0) (2026-10-03)

### Features

* add opt-in generate_index_page index table ([#120](https://github.com/timo-reymann/mkdocs-decision-records/issues/120)) ([9beb2e8](https://github.com/timo-reymann/mkdocs-decision-records/commit/9beb2e8c09716ba256091521680b7a54f95e9408))

## [3.1.1](https://github.com/timo-reymann/mkdocs-decision-records/compare/3.1.0...3.1.1) (2026-10-02)

### Bug Fixes

* fall back to the page's H1 when no frontmatter title is set ([#119](https://github.com/timo-reymann/mkdocs-decision-records/issues/119)) ([c599cb7](https://github.com/timo-reymann/mkdocs-decision-records/commit/c599cb766419bbd96f2fafb6e4ca3d46db227fd3))

## [3.1.0](https://github.com/timo-reymann/mkdocs-decision-records/compare/3.0.1...3.1.0) (2026-08-26)

### Features

* expose page url, deciders and ticket in decision_index.json ([#117](https://github.com/timo-reymann/mkdocs-decision-records/issues/117)) ([2468f16](https://github.com/timo-reymann/mkdocs-decision-records/commit/2468f160524baabe632636b0c3c23732e4a2cb5c))

## [3.0.1](https://github.com/timo-reymann/mkdocs-decision-records/compare/3.0.0...3.0.1) (2026-08-26)

### Bug Fixes

* do not flag a decision record page as a duplicate of itself ([#116](https://github.com/timo-reymann/mkdocs-decision-records/issues/116)) ([bd6b9a9](https://github.com/timo-reymann/mkdocs-decision-records/commit/bd6b9a938c848ed1a6f32a5f431bfc224a889852))

## [3.0.0](https://github.com/timo-reymann/mkdocs-decision-records/compare/2.4.4...3.0.0) (2026-08-26)

### ⚠ BREAKING CHANGES

* Drop python 3.12 support officially

### Features

* Drop python 3.12 support officially ([33705ba](https://github.com/timo-reymann/mkdocs-decision-records/commit/33705baad7c1d4f2973df3f2ae02cf1b4ba3567d))

## [2.4.4](https://github.com/timo-reymann/mkdocs-decision-records/compare/2.4.3...2.4.4) (2026-08-26)

### Bug Fixes

* Correct return type annotation in _require_meta ([2f00834](https://github.com/timo-reymann/mkdocs-decision-records/commit/2f00834ff82237a104403c1f8054b1deecfc6580))

## [2.4.3](https://github.com/timo-reymann/mkdocs-decision-records/compare/2.4.2...2.4.3) (2026-08-26)

### Bug Fixes

* **ci:** Fix build ([75d8a32](https://github.com/timo-reymann/mkdocs-decision-records/commit/75d8a320a01b91c062331a73e3e5d2b9624497fd))

## [2.4.2](https://github.com/timo-reymann/mkdocs-decision-records/compare/2.4.1...2.4.2) (2026-08-25)

### Bug Fixes

* Rename sonar config to .sonarcloud.properties for automatic analysis ([4dcec63](https://github.com/timo-reymann/mkdocs-decision-records/commit/4dcec63ca37f54f10018942ba57988fb64ded43a))

## [2.4.1](https://github.com/timo-reymann/mkdocs-decision-records/compare/2.4.0...2.4.1) (2026-08-25)

### Bug Fixes

* Remove duplicate ID prefix ([2b95d5b](https://github.com/timo-reymann/mkdocs-decision-records/commit/2b95d5b924ea04722fa1f47e3e3d17b0895cc4e9))
* Update demo ADR superseded_by format to use numeric ID ([acf6cce](https://github.com/timo-reymann/mkdocs-decision-records/commit/acf6cceaf2d39f12e8618d7ad69ad6dfa9b98a84))

## [2.4.0](https://github.com/timo-reymann/mkdocs-decision-records/compare/2.3.2...2.4.0) (2026-08-25)

### Features

* Migrate project to uv ([9aadc9a](https://github.com/timo-reymann/mkdocs-decision-records/commit/9aadc9a1601ea64ee4668cd1f66ec689e328e0d9))

## [2.3.2](https://github.com/timo-reymann/mkdocs-decision-records/compare/2.3.1...2.3.2) (2026-08-17)

### Bug Fixes

* exempt index.md pages from decision-record id/title processing ([#114](https://github.com/timo-reymann/mkdocs-decision-records/issues/114)) ([691a4f6](https://github.com/timo-reymann/mkdocs-decision-records/commit/691a4f6efce73d36088f645d6441b47924c3cc59))

## [2.3.1](https://github.com/timo-reymann/mkdocs-decision-records/compare/2.3.0...2.3.1) (2026-04-23)

### Bug Fixes

* [[#99](https://github.com/timo-reymann/mkdocs-decision-records/issues/99)] accept zero-padded integer ids in length validation ([9871601](https://github.com/timo-reymann/mkdocs-decision-records/commit/98716013191e813676a6cbba7e7ada10a8545d48))

## [2.3.0](https://github.com/timo-reymann/mkdocs-decision-records/compare/2.2.0...2.3.0) (2026-04-21)

### Features

* [[#98](https://github.com/timo-reymann/mkdocs-decision-records/issues/98)] Add configurable id length and configurable length ([0cdfc98](https://github.com/timo-reymann/mkdocs-decision-records/commit/0cdfc98d24c820812568ed32fab59e557241bd30))

## [2.2.0](https://github.com/timo-reymann/mkdocs-decision-records/compare/2.1.3...2.2.0) (2026-04-03)

### Features

* add ProperDocs support and MkDocs version pinning ([ec26b5f](https://github.com/timo-reymann/mkdocs-decision-records/commit/ec26b5ffe4d8b88170e98417347daee618fcb07b))

## [2.1.3](https://github.com/timo-reymann/mkdocs-decision-records/compare/2.1.2...2.1.3) (2025-12-06)

### Bug Fixes

* [[#81](https://github.com/timo-reymann/mkdocs-decision-records/issues/81)] Fix for windows ([#82](https://github.com/timo-reymann/mkdocs-decision-records/issues/82)) ([240f9b8](https://github.com/timo-reymann/mkdocs-decision-records/commit/240f9b80f87640ad130f9eaf79787c3c2b8b4c9f))

## [2.1.2](https://github.com/timo-reymann/mkdocs-decision-records/compare/2.1.1...2.1.2) (2025-11-20)


### Bug Fixes

* [[#78](https://github.com/timo-reymann/mkdocs-decision-records/issues/78)] Check if markdown file is in decision folder for parsing frontmatter for id ([#79](https://github.com/timo-reymann/mkdocs-decision-records/issues/79)) ([3382bc1](https://github.com/timo-reymann/mkdocs-decision-records/commit/3382bc19deef54556c0f9bd1e21b0ed584517422))

## [2.1.1](https://github.com/timo-reymann/mkdocs-decision-records/compare/2.1.0...2.1.1) (2025-11-07)


### Bug Fixes

* Fix documentation for status and superseded_by ([f06e9fe](https://github.com/timo-reymann/mkdocs-decision-records/commit/f06e9fef41eca340aad7d3450ff039b6c56e9fc8))

## [2.1.0](https://github.com/timo-reymann/mkdocs-decision-records/compare/2.0.0...2.1.0) (2025-11-07)


### Features

* Add superseded_by field link support ([#71](https://github.com/timo-reymann/mkdocs-decision-records/issues/71)) ([10def52](https://github.com/timo-reymann/mkdocs-decision-records/commit/10def52f36f07b491b8db49ef2c15dc395c23db7))

## [2.0.0](https://github.com/timo-reymann/mkdocs-decision-records/compare/1.2.2...2.0.0) (2025-11-06)


### ⚠ BREAKING CHANGES

* Add superseded_by field

### Features

* Add superseded_by field ([d2e8fde](https://github.com/timo-reymann/mkdocs-decision-records/commit/d2e8fdecfb1803a122f4451e61d33788076669bc))

## [1.2.2](https://github.com/timo-reymann/mkdocs-decision-records/compare/1.2.1...1.2.2) (2024-12-10)


### Bug Fixes

* Make material dev dependency to avoid pulling in theme dependency ([e64d99a](https://github.com/timo-reymann/mkdocs-decision-records/commit/e64d99a2992c0d5b81fb86a1bbfcce6e9f6bd128))

## [1.2.1](https://github.com/timo-reymann/mkdocs-decision-records/compare/1.2.0...1.2.1) (2024-12-10)


### Bug Fixes

* Add metadata to pypi project ([6b89f4b](https://github.com/timo-reymann/mkdocs-decision-records/commit/6b89f4beff40e1126f94e103819c6ee696c17f9d))

## [1.2.0](https://github.com/timo-reymann/mkdocs-decision-records/compare/1.1.0...1.2.0) (2024-12-09)


### Features

* Check for same id of decision records ([f3c76a4](https://github.com/timo-reymann/mkdocs-decision-records/commit/f3c76a4bde2c93bc9b4b6af8a7fde6120948fbcb))

## [1.1.0](https://github.com/timo-reymann/mkdocs-decision-records/compare/1.0.0...1.1.0) (2024-12-09)


### Features

* Add demo link to README ([49f80c4](https://github.com/timo-reymann/mkdocs-decision-records/commit/49f80c43cbcc2cb55ec7c57bae80879dcbf52f2c))

## 1.0.0 (2024-12-09)


### Features

* Add initial draft ([3a1bdb7](https://github.com/timo-reymann/mkdocs-decision-records/commit/3a1bdb7273ff100d449ef509f378c2f8fe18ce2f))
* Allow configuring required decider count ([5ca3c1c](https://github.com/timo-reymann/mkdocs-decision-records/commit/5ca3c1c146e70aecefa4809ea04bfca3f24849d6))
* Support lifecycle configuration ([b7eaea9](https://github.com/timo-reymann/mkdocs-decision-records/commit/b7eaea96b9118f20f10a46f550ebea3e8fdc7419))
