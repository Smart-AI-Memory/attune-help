# Changelog

All notable changes to `attune-help` are documented here.

## 0.13.0 — 2026-07-11

The alias-promotion minor. The 12 template alias sets proven by
attune-rag's alias-expansion-sweep move from attune-rag's
`aliases_override.json` (always a temporary home) into template
frontmatter, their long-term home — so the aliases ship with the
templates themselves.

### Added

- **182 retrieval aliases across 12 templates** promoted into
  frontmatter (#9, #24). Purely additive: existing aliases preserved
  verbatim; 221 distinct aliases corpus-wide, verified globally
  unique, every promoted alias clears the retriever's 2-stemmed-token
  minimum. Fixture benchmark: overall P@1 73.4% (gate ≥73%), R@3
  83.2%; the small P@1 shift vs 0.12.0 is the retriever's 500-char
  content preview now seeing larger frontmatter — root-cause fix
  tracked in attune-rag (strip frontmatter from the preview,
  measured +1.4pp). attune-rag retires the override entries and bumps
  its pin to `>=0.13.0,<0.14` in the companion PR that closes #9.

## 0.12.0 — 2026-07-06

The shim-sunset minor. Removes the authoring re-export shims on the
schedule announced in 0.11.0, and ships the retrieval-quality and
session-storage work that has been on `main` since late June.

### Removed (BREAKING — announced in 0.11.0)

- **The deprecated authoring shims are gone**: `attune_help.manifest`,
  `attune_help.staleness`, `attune_help.freshness`, and
  `attune_help.freshness.symbols` no longer exist (removal promised for
  the next minor after 0.11.0, target 2026-07-07). Import from
  `attune_author.*` instead — the modules moved there in 0.11.0
  unchanged. Importing the old paths now raises `ModuleNotFoundError`.
- **The `[authoring]` extra is removed** — it existed only to keep the
  shims resolving. `pip install attune-help[authoring]` will no longer
  install `attune-author`; depend on `attune-author` directly if you
  use the authoring surface.
- The `test-no-authoring-extra` CI job is retired (both CI paths are
  identical without the extra); `test_zero_dep_install.py` now guards
  that the removed module paths *stay* removed.

### Added

- **`BackendSessionStorage`** — KV-backed `SessionStorage`: inject any
  key/value backend (`stash`/`retrieve`) for cross-host session
  continuity. Same schema, TTL, and legacy migration as
  `LocalFileStorage`; backend errors never propagate (reads fall back,
  writes log-and-continue). No new required deps — ADR-002 intact. (#12)
- **Plugin quickstart template** — RAG-retrievable quickstart for
  getting started with the attune-ai plugin, with its path-keyed
  summary entry so it surfaces in retrieval without a corpus
  regeneration. (#18)

### Fixed

- **Retrieval quality: overall P@1 lifted to 75.1%** on the fixture
  corpus, restoring comfortable headroom above the 73% regression gate,
  by strengthening owner template summaries to lead with the exact
  vocabulary their queries use (ranking fix — recall was already 83%).
  (#20, #21)
- `LocalFileStorage` tests no longer touch the real home directory
  (session-dir isolation + a leak-guard test). (#16, #17)

### Changed

- Model references in templates/scripts migrated from dated snapshots
  to stable aliases. (#11)
- Zero-dep install tests build their venvs with `uv venv` (stdlib
  `ensurepip` is unreliable on some CPython builds). (#14)

### Internal

- Coverage uploads to Codecov (#10); pre-commit parity with attune-ai
  (#19); Claude Code session hooks, drift-guard, and the
  spec-status-integrity hook vendored from attune-ai canonical
  (#13, #15).

## 0.11.1 — 2026-05-25

### Fixed

- **ADR-002 restored.** `attune-author` is no longer a required dependency
  of `attune-help` — moved back to the `[authoring]` optional extra. The
  0.11.0 release note that declared `attune-author>=0.7.0` as a new
  required dep was a regression against ADR-002 ("zero required deps
  beyond `python-frontmatter`"); this release reverses it. Users who
  consume the deprecated `attune_help.manifest` / `staleness` /
  `freshness` shims now get a clear `ImportError` pointing them at
  `pip install attune-help[authoring]` instead of a transitive install.

### Added

- **44 new tests across 5 new files** (309 passing total): zero-dep
  install smoke test (real venv, `@pytest.mark.slow`), reusable
  `StorageProtocolTester` mixin, direct `_find_template_file` /
  `_parse_template_file` / cache tests (incl. CWE-22 path-traversal
  guard), `AttuneHelpAdapter` protocol-conformance tests, and direct
  unit tests for `_require_str` + the MCP engine/server factories.
- **Branch-coverage gate at 81%** (currently 82.31%), enforced via
  `pyproject.toml`'s `[tool.coverage.*]` + a coverage cell on the
  `ubuntu-latest × py3.11` matrix entry in CI. Coverage report
  uploaded as an artifact.
- **New `test-no-authoring-extra` CI job** that verifies the
  `pytest.importorskip("attune_author")` skip path actually works
  when the optional extra isn't installed.
- **`live` pytest marker registered** (deselected by default via
  `addopts = "-ra -m 'not live'"`). attune-help makes no LLM calls
  today; the marker is reserved so future tests have a consistent home.
- **CI guard against `ANTHROPIC_API_KEY` in the default test env** —
  fails fast as a regression alarm in both the matrix job and the
  `test-no-authoring-extra` job.

### Changed

- `tests/README.md` replaces its inline LLM-mocking section with a
  pointer to the workspace-level `testing-conventions.md` (umbrella
  spec). Single source of truth across the attune-* family.

### Dependencies

- **Correction:** the 0.11.0 entry incorrectly declared
  `attune-author>=0.7.0` as a new *required* dependency. It was always
  intended to be the `[authoring]` extra; 0.11.0 shipped with it
  required by mistake, and 0.11.1 restores the intended shape. No
  action needed for users who installed `attune-help[authoring]`;
  users who installed bare `attune-help` and hit shim ImportErrors
  should add the `[authoring]` extra explicitly.

## 0.11.0 — 2026-05-08

### Changed (deprecation)

- **`attune_help.manifest`, `attune_help.staleness`, and
  `attune_help.freshness` (+ `attune_help.freshness.symbols`) moved to
  `attune_author.*`.** The original modules now ship as thin re-export
  shims that emit `DeprecationWarning` on import. Update your imports:

      # before
      from attune_help.manifest import Feature, FeatureManifest

      # after
      from attune_author.manifest import Feature, FeatureManifest

  The shims will be **removed in the next minor release of
  attune-help (target: 2026-07-07)**. After that release, importing
  from the old paths raises `ImportError`.

- The package no longer re-exports manifest / staleness symbols from
  its top-level (`attune_help.Feature`, `attune_help.StalenessReport`,
  …). Import them from `attune_author` directly. A plain
  `import attune_help` is now warning-free during the deprecation
  window.

### Added

- **`attune_help.adapters.rag.AttuneHelpAdapter`** — implements
  `attune_rag.corpus.help_adapter.HelpCorpusAdapter` so attune-rag's
  `AttuneHelpCorpus` can be built without a dynamic import of
  attune-help. Pairs with `attune-rag` 0.1.10's typed adapter
  protocol. Closes finding **#1** (ADR-002 violation) of the
  2026-05-07 architecture review.

### Dependencies

- New required: `attune-author>=0.7.0`. Transitional — required only
  while the deprecated shims live. Removed together with the shims
  on 2026-07-07.

## 0.10.0 — 2026-04-30

### Added

- **Phase 1 semantic freshness** — `attune_help.freshness` package with
  `SymbolExtractor` and `SymbolRecord`. Extracts normalized public-symbol
  signatures from Python source using `ast`; stable across docstring edits,
  body rewrites, and formatter passes, but changes on parameter, return-type,
  decorator, or base-class edits.

- **`compute_semantic_hash`** in `attune_help.staleness` (also exported from
  `attune_help`). For pure-Python features, hashes the aggregated
  `signature_hash` values of every public symbol rather than raw file bytes.
  Result: docstring-only edits and `black`/`ruff` formatter passes no longer
  trigger spurious template regeneration. Non-Python files and features with
  mixed content fall back to the existing byte-SHA path transparently.
  `SyntaxError` in a `.py` file also falls back gracefully.

- **`compute_source_hash` is now semantic-aware** — the function signature
  is unchanged; pure-Python features automatically use semantic hashing from
  this release. No frontmatter format changes; existing templates regenerate
  exactly once on the next maintenance pass and then stabilize.

- **`scripts/validate_against_corpus.py`** — 3-sweep dev harness (parse
  integrity, determinism, HEAD vs HEAD^ drift classification). Validated
  clean against the attune-ai corpus: 323 `.py` files across 24 features,
  zero parse errors, 24/24 deterministic, zero signature drifts.

- **`aliases` frontmatter** on three templates so the alias-weighted RAG
  retriever surfaces them on synonym queries:
  - `concepts/tool-refactor-plan.md` — aliases: technical debt, code cleanup
  - `concepts/tool-release-prep.md` — aliases: publish to PyPI, ship, deploy
  - `references/tool-doc-orchestrator.md` — aliases: doc pipeline, documentation workflow

### Changed

- `.gitignore` now excludes `.pypirc` to prevent credential leaks.

### Known limitations

- Pure re-export shim modules (files that only contain `from pkg import …`
  with no function or class definitions) produce zero symbols. Features whose
  `files:` list points exclusively to shims will hash as if empty. Mitigation:
  list the upstream implementation file alongside the shim in `features.yaml`.
  Full per-symbol frontmatter (Option B) is deferred pending telemetry.

---

## 0.9.0 — 2026-04-24

Supersedes the unreleased 0.8.0 draft. Combines the manifest +
staleness extraction from that draft with multi-doc support and
a top-level narrative-docs bucket.

### Added

- **`manifest.py`** — Feature manifest parser with project-doc field
  support. Extends the `Feature` dataclass with `doc_kinds`,
  `doc_paths` (list), `arch_path`, and `doc_nav_section` fields so
  `features.yaml` can register generated `docs/` output paths
  alongside existing `.help/` template mappings. Exports
  `load_manifest`, `save_manifest`, `match_files_to_features`,
  `resolve_topic`, `is_safe_feature_name`, and `slugify`.

- **`Feature.doc_paths: list[str]`** — A feature may now register
  multiple docs. Single-file features (e.g. `cli` →
  `cli-reference.md`) set one entry; multi-file features (e.g.
  `memory` with four how-to guides) set the full list.
  `Feature.__post_init__` coalesces between `doc_path` (scalar,
  deprecated) and `doc_paths` (list) so callers can read either
  attribute without a None mismatch. Loader accepts both forms;
  writer always emits `doc_paths`.

- **Top-level `_docs:` bucket** — Hand-written narrative docs that
  don't belong to any single feature (FAQ, glossary, installation,
  etc.) can be registered in the manifest via a `_docs:` list at
  the top level. Exposed as `FeatureManifest.docs: list[str]`.
  Tracked for discovery and mkdocs nav; never regenerated from
  source.

- **`staleness.py`** — Dual-format staleness detection covering both
  `.help/` templates and project `docs/` files in one
  `check_staleness()` call. Iterates `doc_paths` so a feature with
  multiple registered docs produces one `DocStaleness` entry per
  path.

  - Help templates: reads `source_hash` from YAML frontmatter in
    `concept.md` (unchanged behaviour).
  - Project docs: reads `source_hash` from an HTML comment footer
    appended by `attune-author`'s doc generator:
    `<!-- attune-generated: source_hash=... feature=... kind=... generated_at=... -->`.
    Reports a doc as stale when the hash mismatches or the file is
    absent entirely.

  New data classes: `DocStaleness`, updated `StalenessReport` with
  `help_entries` / `doc_entries` split and `stale_docs` property.
  New helpers: `parse_doc_footer`, `build_doc_footer`,
  `compute_source_hash`.

- **Public API exports** — all new symbols are exported from
  `attune_help.__init__` so `attune-author` can import them without
  reaching into submodules.

### Migration

- Legacy manifests using `doc_path: <scalar>` continue to load —
  the loader coalesces the scalar into a single-entry `doc_paths`
  list. No YAML changes required for consumers still on the
  scalar form.
- Consumers reading attributes should prefer `feature.doc_paths`
  going forward. `feature.doc_path` remains populated as
  `doc_paths[0]` for backward compatibility.

## 0.7.0 — Unreleased

### Added

- **Path-keyed summary sidecar** for RAG consumers.
  `src/attune_help/templates/summaries_by_path.json`
  maps template paths (`concepts/tool-bug-predict.md`)
  to keyword-rich, declarative summaries. attune-rag's
  `DirectoryCorpus` reads this schema directly — the
  existing feature-keyed `summaries.json` was silently
  ignored by path-keyed consumers.
- **Per-feature query fixtures** under
  `src/attune_help/templates/fixtures/{feature}.yaml`.
  Each fixture lists 25 natural-language queries a
  user would ask for that feature. Three jobs: polish
  pipeline input (`target_keywords`), per-feature
  regression benchmark, and contrastive training data
  if embeddings ship later.
- **Dev-only polish + benchmark scripts** under
  `scripts/`:
  - `generate_fixtures.py` — LLM-generates the 25-query
    fixture per feature via Claude Haiku 4.5.
  - `polish_summaries.py` — LLM-polishes each template
    into a length-bounded, keyword-rich,
    differentiation-aware summary.
  - `benchmark_all_fixtures.py` — runs every feature's
    fixtures through attune-rag and reports per-feature
    + overall Precision@1 / Recall@3.
  - `differentiation_hints.yaml` — per-feature USP
    statements that prevent cross-routing between
    overlapping features.
- **User-facing CLI** — `attune-help` console script
  exposes `lookup`, `list`, `search`, and `simpler`
  subcommands over the same `HelpEngine` API the MCP
  server uses. `python -m attune_help` also works.

### Retrieval quality (26 features × 25 queries = 650)

| Metric | Before (0.5.1) | After (0.7.0) |
|---|---|---|
| Precision@1 | ~0% effective (summaries ignored) | **71.7%** |
| Recall@3 | ~0% effective | **81.5%** |

Clears the 70% P@1 gate pre-committed in
[attune-ai/docs/rag/embeddings-decision-2026-04-17.md](https://github.com/Smart-AI-Memory/attune-ai/blob/main/docs/rag/embeddings-decision-2026-04-17.md).
Moves the fastembed v0.2.0 embeddings track from
"committed next milestone" to "deferred / optional".

Known quality variance: 6 features below the 60% P@1
gate (spec, code-quality, planning, refactor-plan,
workflow-orchestration, security-audit) demonstrate
the mutual-competition effect — once every feature has
polished summaries, overlapping features steal each
other's queries. Scheduled for 0.7.1 follow-up with
targeted differentiation tuning.

### Changed

- **Development Status promoted to Beta** (was Alpha).
  attune-help is now a core dependency of attune-ai
  (Production/Stable).
- **PyPI project URLs** point to the extracted repo
  (`Smart-AI-Memory/attune-help`). Added `Changelog`
  and `Issues` URLs.

### Consumer impact

- attune-ai and attune-author both currently pin
  `attune-help>=0.5.1,<0.6`. Those caps need to bump to
  `<0.8` and attune-rag's `DirectoryCorpus` should be
  pointed at `summaries_by_path.json` (new schema) so
  the +72% P@1 lift actually reaches users. Tracked as
  attune-rag 0.1.2.
- The originally-planned 0.6.0 release (CLI + Beta
  classifier only) was never published; its scope is
  rolled forward into this 0.7.0 release.

## 0.5.1 — 2026-04-12

### Fixed

- **[BLOCKING]** `lookup_simpler` MCP handler created a
  fresh `LocalFileStorage()` to read depth back instead
  of using the engine's own storage instance — broke
  custom storage backends.
- `list_topics` parameter renamed from `type` to
  `type_filter` to avoid shadowing the Python builtin.
- `precursor_warnings` extension and filename maps
  extracted to module-level constants (`_EXT_TAGS`,
  `_NAME_TAGS`), reducing the method from 110 to ~10
  lines.
- Handlers category-name map consolidated: now imports
  `_PREFIX_MAP` from `templates.py` instead of
  re-declaring it.
- Repeated string-validation boilerplate across all 10
  MCP handlers extracted into a shared `_require_str()`
  helper (~30 lines removed).
- `_auto_detect_renderer` return typed as
  `Callable[[PopulatedTemplate], str]` instead of `Any`.
- Added `from __future__ import annotations` to
  `demos/__init__.py`.

### Tests

- 20 new tests: renderer branches (error/warning/tip,
  marketplace, CLI plain), `engine.get()` coverage, and
  MCP handler error-path coverage.
- Overall coverage: 78% → 84%.

## 0.5.0 — 2026-04-11

MCP layer catches up to the 0.4 `HelpEngine` public API.
Everything added to the Python API in 0.4 is now
reachable from an MCP client.

### Added

- **`lookup_simpler`** MCP tool — step a topic one depth
  level back down, mirroring `HelpEngine.simpler()`.
- **`lookup_list_topics`** MCP tool — flat slug
  enumeration optionally filtered by type
  (`concepts`, `tasks`, `references`, …).
- **`lookup_search`** MCP tool — fuzzy slug search
  returning ranked `{slug, score}` hits.
- **`lookup_suggest`** MCP tool — "did you mean" slug
  suggestions.
- `lookup_reset` now accepts an optional `topic`
  parameter to clear a single topic instead of the full
  session, mirroring `HelpEngine.reset(topic)`.
- `lookup_status` now returns the full per-topic depth
  map (`topics`) and LRU order (`order`) alongside the
  legacy `last_topic` / `depth_level` fields.
- `"json"` is now an accepted renderer across every MCP
  tool that renders content — previously only reachable
  from the Python API.
- Public `attune_help.engine.VALID_RENDERERS` constant so
  downstream code can derive allowlists from the same
  source the engine uses.

### Fixed

- Renderer allowlist drift between `HelpEngine` and the
  MCP layer. The handler `_VALID_RENDERERS` frozenset
  and the `tool_schemas` JSON enum now both derive from
  `engine.VALID_RENDERERS`, so adding a renderer to the
  engine automatically propagates to MCP.
- MCP `lookup_reset` previously wrote the legacy
  (pre-0.4) session schema, bypassing the per-topic
  history introduced in 0.4. It now delegates to
  `HelpEngine.reset()`, which writes the current schema.
- MCP tool count assertion was hardcoded. It now uses
  the dispatch table as the source of truth so adding
  tools no longer forces mechanical test updates.

### Changed

- Nothing breaking. All existing MCP tool names and
  response shapes are preserved. New fields on
  `lookup_status` are additive; the `topic` parameter on
  `lookup_reset` is optional.

## 0.4.0 — 2026-04-11

### Added

- `HelpEngine.list_topics(type=None, limit=None)` —
  enumerate available topic slugs.
- `HelpEngine.search(query, limit=10)` — fuzzy slug
  search returning `(slug, score)` tuples.
- `HelpEngine.suggest(topic, limit=5)` — ranked
  suggestions for misspelled topics.
- `HelpEngine.lookup(..., suggest_on_miss=True)` — opt-in
  "did you mean" string when a lookup fails.
- `HelpEngine.simpler(topic)` — step one depth level
  back down without resetting session state.
- `HelpEngine.reset(topic=None)` — clear depth for one
  topic or the whole session.
- `HelpEngine.set_renderer(name)` — swap renderer at
  runtime.
- `renderer="json"` — deterministic structured output for
  apps, web dashboards, and snapshot tests.
- New `attune_help.discovery` module (topic index,
  search, suggest).
- `precursor_warnings` now recognizes JavaScript,
  TypeScript, JSX/TSX, Rust, Go, Ruby, and Java files.

### Fixed

- `HelpEngine.preamble()` now resolves real bundled
  templates. Previously it only looked at the nested
  `<feature>/task.md` demo layout and silently returned
  `None` for the flat `tasks/use-<feature>.md` tree.
- Progressive depth no longer resets when users
  interleave topics. Per-topic depth history replaces
  the single-slot `last_topic`, bounded by an LRU cap
  of 32 topics.
- Depth-2 lookups now emit a terminal prompt
  (`"reference — deepest level; say 'simpler' to step
  back"`) instead of nothing.
- `render_claude_code` no longer drops the body for
  `concept`, `task`, or unknown template types.
- `HelpEngine.get_summary()` falls back to the bundled
  `summaries.json` when an override directory doesn't
  ship one.
- `auto` renderer now respects `sys.stdout.isatty()` —
  piped output gets plain text, terminal output gets
  rich.

### Changed

- Unknown renderer names now raise `ValueError` in
  `HelpEngine.__init__` and `set_renderer()`. Previously
  they logged a warning and silently fell back to
  `plain`.
- Session schema gains `topics` and `order` fields for
  per-topic depth tracking. Legacy session files are
  read-migrated transparently — no action required for
  existing users.

## 0.3.1

Previous release. See git history for details.
