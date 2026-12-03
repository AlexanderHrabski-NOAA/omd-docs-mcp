# OMD Library Docs MCP Server

A local, read-only documentation retrieval server for GitHub Copilot Agent
mode and Claude Code. **omd** indexes nineteen collections by default, with two
optional PyTorch collections — ESMF/NUOPC,
Kokkos, Kokkos Kernels, NWS-HPC production standards, JEDI, CCPP, CCPP-SCM,
grib2io, Dask, dask-jobqueue, ecFlow, UFS Weather
Model, MOM6, CICE, FV3, MPAS, uwtools, FMS and the NOAA RDHPCS user
documentation — and retrieves complete
manual sections, Fortran routines and C++ examples with release provenance
and citations. It separates API requirements, examples, framework
implementation, and your application code.

There is no generated briefing or local LLM in the retrieval path: the coding
agent gets original evidence and is instructed to read it before making
changes. This replaces the earlier general PDF/Ollama server.

## Collections

ESMF, Kokkos, standards, JEDI, CCPP, Dask, dask-jobqueue, ecFlow, UFS, CICE,
FV3, MPAS and RDHPCS source snapshots are bundled in the
repository. PyTorch and PyTorch Forecasting are optional collections; enable
them explicitly during the Docker build to fetch their versioned HTML docs.
The MOM6, uwtools and FMS sites are crawled from
`https://mom6.readthedocs.io/en/main/`,
`https://uwtools.readthedocs.io/en/main/` and `https://noaa-gfdl.github.io/FMS/`
while building the Docker image. The generated `corpus.json` manifest and SQLite index are build artifacts, not
committed inputs.

| Collection | Content | Version label | Units |
| --- | --- | --- | --- |
| `esmf` | NUOPC Layer Reference Manual (9 pages), Building a NUOPC Model guide (6 files), Fortran Reference Manual (10 files), **C Reference Manual (10 files)**, NUOPC model/cap **and driver** examples, and the NUOPC framework implementation — official ESMF **8.9.1** release sources — plus the 51 NUOPC application prototypes from the separate `nuopc-app-prototypes` repository (patch/8.9.1 branch commit `1645f4471da271e518213ceb574b0ada0ff3a169`) | `8.9.1` | 3480 |
| `kokkos` | Kokkos core wiki/docs repository at commit `3cf2e0638b2419f4631fa85ea2b9aca47004dc18` | `snapshot-3cf2e0638b24` | 1610 |
| `kokkos-kernels` | Kokkos Kernels release documentation at commit `30ad8eddc07f98f73ad22d5ed59cbea78277b03e`, plus referenced C++ examples | `5.2.2` | 641 |
| `nws-hpc-standards` | NWS/WCOSS NCEP implementation standards, tag `v11.0.0` (commit `d0e8f079b66891d39fe7494a1c68bd7c77639425`), matching RTD `/en/stable/` | `11.0.0` | 22 |
| `jedi` | JEDI data assimilation documentation, develop commit `7cd222915252711893bf341bc1b67ffef3b2824a`, matching RTD `/en/latest/` | `snapshot-7cd222915252` | 1900 |
| `ccpp` | CCPP technical documentation (`NCAR/ccpp-doc` main commit `a2f65334fda991fb7aa6a37716c003533529370e`), matching RTD `/en/latest/` | `snapshot-a2f65334fda9` | 140 |
| `ccpp-scm` | CCPP Single Column Model (SCM) technical guide (`NCAR/ccpp-scm` main commit `a52680b013066e0f3135d63ae587ced18a434e86`), matching RTD `/en/latest/` | `snapshot-a52680b01306` | 95 |
| `pytorch` | Optional: complete PyTorch HTML docs under `https://docs.pytorch.org/docs/2.14/` | `2.14` | opt-in build |
| `pytorch-forecasting` | Optional: complete PyTorch Forecasting HTML docs under `https://pytorch-forecasting.readthedocs.io/en/v1.0.0/` | `1.0.0` | opt-in build |
| `dask` | Dask documentation source at release tag `2026.8.0` (commit `9dc535daa30d`); autosummary API pages are stubs in source and expand only on the rendered site | `2026.8.0` | bundled |
| `dask-jobqueue` | dask-jobqueue documentation source at release tag `0.9.0` (commit `b91983d8192c`) | `0.9.0` | bundled |
| `ecflow` | ecFlow documentation source at release tag `5.19.0` (commit `b6c3ef73323e`), including the committed Python/REST client API pages | `5.19.0` | bundled |
| `ufs-weather-model` | UFS Weather Model Users Guide source at release tag `Release/P8b` (commit `9b6b7402de2c`) | `P8b` | bundled |
| `mom6` | Complete MOM6 HTML docs crawled from `https://mom6.readthedocs.io/en/main/` (the authoritative site; includes the Doxygen API reference that exists only rendered; corresponds to main commit `0e9a5611a9f6`) | `snapshot-main` | generated during build |
| `cice` | CICE documentation source at release tag `CICE6.6.3` (commit `c734c12bfb19`); BSD-3-Clause `LICENSE.pdf` retained beside the corpus | `6.6.3` | bundled |
| `fv3` | FV3 LaTeX technical guide (`fv3_technical_2021.tex`) at release tag `FV3-202604-public` (commit `6f658bd00ffa`), plus example Fortran/README files; Jupyter notebooks are not indexed | `202604` | bundled |
| `mpas` | MPAS-Dev/MPAS-Documents (the authoritative MPAS documentation repository) master commit `69b46ed16748` — user's guides, developer's guide and design documents in LaTeX; no upstream license file, attribution recorded | `snapshot-69b46ed16748` | bundled |
| `rdhpcs` | NOAA RDHPCS user documentation (Hera, Jet, Gaea, Ursa, PPAN, Slurm, accounts, data transfer, software) — Sphinx source from `NOAA-RDHPCS/noaa-rdhpcs.github.io` main commit `833f834a7afb`, the source of `https://docs.rdhpcs.noaa.gov/`; no release tags (rolling snapshot, not release-certified); CC0-1.0 license retained. System details change often: verify against the live site | `snapshot-833f834a7afb` | bundled |
| `grib2io` | NOAA-MDL grib2io documentation source at release tag `v2.8.1`; acquisition records the resolved commit and retains its MIT license | `2.8.1` | fetched during build |
| `uwtools` | Complete Unified Workflow Tools HTML docs crawled from `https://uwtools.readthedocs.io/en/main/` (the authoritative site; includes the Sphinx autodoc API reference that exists only rendered; the site declares release 2.22.0 and was built from main commit `8c902887ed04`) | `snapshot-main` | generated during build |
| `fms` | Complete FMS Doxygen HTML docs crawled from `https://noaa-gfdl.github.io/FMS/` (the authoritative site, rebuilt by NOAA-GFDL/FMS on each published release; observed built from release tag `2026.03`, commit `6534c3e4c6e4`) | `2026.03` | generated during build |

Unit counts for fetched collections are reported by `list_collections` after
building the index. Kokkos pins are recorded in `kokkos-lock.json` (stable releases checked
2026-10-05), NWS/JEDI/CCPP pins in `standards-lock.json` (checked 2026-10-06),
and `fetch_corpus.py` pins the NUOPC application prototypes in
`corpus.catalog.json`.

### Retrieval

Search combines SQLite FTS5/BM25 with a precomputed dense vector index. FTS
preserves exact API, symbol and configuration-key matches; semantic retrieval
can also find sections phrased differently from a natural-language question.
The two ranked lists are combined, with exact title and API matches retained as
strong signals. The vector index uses FastEmbed's 384-dimensional
`BAAI/bge-small-en-v1.5` ONNX model over each section's title and opening text.
Corpus vectors are built during Docker image creation; local indexes can add
them with `uv run src/build_embeddings.py`.
The query encoder loads lazily from the packaged local cache, so runtime search
does not need model-download access. FTS-only indexes continue to work without
the vector tables.

The importer verified each clean checkout and the official release labels.
The ESMF examples are release examples, not examples compiled/tested by this
project. HTML is preferred over PDF because API boundaries and section anchors
are explicit, keeping original signatures, argument descriptions and examples
together. The ESMF source license is in `corpus/LICENSE`; the JEDI license is
`corpus/jedi/COPYING` and the NWS disclaimer is
`corpus/nws-hpc-standards/DISCLAIMER.md`. The prototypes repository and
`NCAR/ccpp-doc` do not ship a top-level license file in the fetched trees;
prototype source files carry the Illinois-NCSA header. Among the weather and
workflow collections, Dask and dask-jobqueue carry BSD-3 `LICENSE.txt`, ecFlow
carries Apache-2.0 `LICENSE` and `NOTICE`, CICE carries BSD-3 `LICENSE.pdf` and
`COPYRIGHT.pdf`, FV3 carries LGPL v3 `LICENSE.md`, MOM6 carries Apache-2.0, and
the UFS Users Guide carries the repository's mixed-component `LICENSE.md` —
each retained beside its corpus directory. uwtools and FMS carry Apache-2.0
`LICENSE` files, likewise retained. grib2io's MIT `LICENSE` is retained
beside its fetched documentation. The RDHPCS documentation repository carries a
CC0-1.0 `LICENSE`, retained beside `corpus/rdhpcs`.
`MPAS-Dev/MPAS-Documents` ships no license file; its attribution is recorded in
the catalog `version_basis`.

### Kokkos

Core documentation is maintained separately from the library release. Its
snapshot is **not certified as a 5.2.2-only manual** and may describe newer or
experimental APIs. Always check version-added notes and your installed version.
No compatibility claim between ESMF and Kokkos is inferred by this server.

ReStructuredText and Markdown documentation are indexed as original sections,
including signatures, parameters and code blocks. Source citations point to
commit-specific GitHub files and line ranges. Formatting directives, substitutions
and cross-references remain in their original form; no Sphinx build is executed.
Kernels `literalinclude` examples are copied from the same release and exposed as
`included_code` IDs in `get_section`; read those using `get_routine`.
Two upstream example references (`apply_householder.cpp`, `householder.cpp`) could
not be resolved in the release checkout. They are recorded in manifest provenance
and returned as `missing_included_code` on affected sections.

Ask your agent:

> Use get_kokkos_context to find the documentation for KokkosBlas::gemm. Read the
> full section and examples, verify execution space and layout requirements,
> then apply it to my code and run the relevant backend tests.

Or select the collection explicitly:

```text
search_docs(query="Kokkos::parallel_for", library="kokkos")
search_docs(query="KokkosSparse::spmv", library="kokkos-kernels", version="5.2.2")
```

`get_nuopc_context` still searches only ESMF 8.9.1. Library isolation prevents
unrelated documentation from filling its results. `get_kokkos_context` returns
separate core and Kernels result lists. `list_collections` shows available version
labels. If multiple versions of one library are indexed, searches require an
explicit version instead of silently mixing them.

### NWS-HPC standards and JEDI

The NWS collection is a pinned release-tag snapshot of an operational policy
document that NCO updates over time. The JEDI collection is a **rolling develop
snapshot**, not certified against any single JEDI software release; its
`docs/conf.py` declares release `8.0.0` (recorded as `target_release`). Verify
against the version you actually build. Neither repo uses `literalinclude`, so no
included-code retrieval applies to these collections.

Ask your agent:

> Use get_nws_context to find the standard environment variables and the
> compath.py utility. Read the full section and cite the RST line range before
> I adjust my J-job.

> Use get_jedi_context to look up ObsGroup and ObsSpace conventions. Read the
> full conventions section, then check it against the JEDI version in my build.

### CCPP

The CCPP collection is a rolling snapshot of the `NCAR/ccpp-doc` main branch.
Its `conf.py` declares release `6.0.0`, but that `target_release` value is
informational metadata rather than certification of a frozen CCPP framework
release. Verify conventions against the CCPP framework actually built in your
environment. Two `literalinclude` scheme templates are indexed as
`included_code` and can be retrieved with `get_routine`.

Ask your agent:

> Use get_ccpp_context to find the scheme template guidance for adding a new
> CCPP physics scheme. Read the full section, retrieve the included templates,
> and compare the conventions to the framework version in my checkout.

### CCPP-SCM

The CCPP-SCM collection is a rolling snapshot of the `NCAR/ccpp-scm` main branch.
Its `conf.py` declares release `7.0.1`, but that `target_release` value is
informational metadata rather than certification of a frozen release. Verify
conventions against the SCM framework actually built in your environment. Three
`literalinclude` case header/namelist targets are indexed as `included_code` and
can be retrieved with `get_routine`.

Ask your agent:

> Use get_ccpp_scm_context to find the case setup guidance for SCM runs. Read
> the full section, retrieve the included case headers/namelists, and compare
> the conventions to the SCM version in my checkout.

## Quick start

Build the image from this repository with Docker and internet access. The build
fetches the weather docs and regenerates the SQLite index;
your MCP client then runs the server in a read-only container:

```sh
docker compose up -d --build
```

PyTorch documentation can be included on demand with
`INCLUDE_PYTORCH=1 docker compose up -d --build`.

Then enable the server in your client.

**GitHub Copilot.** `.vscode/mcp.json` launches `docker run -i --rm --read-only
--pull=never --memory=512m omd-mcp`. Enable it from `MCP: List Servers`.

**Claude Code.** Register the same command as a stdio server:

```sh
claude mcp add --scope user omd -- docker run -i --rm --read-only --pull=never --memory=512m omd-mcp
```

`--scope user` makes the server available in every project; use `--scope project`
to write a shareable `.mcp.json` into the current repository instead. Run `/mcp`
in a Claude Code session to confirm that **omd** is connected and its tools are
listed. The VS Code extension uses the same MCP configuration as the CLI.

Docker and internet access during the build are required. To run the server as
a named container (`omd-mcp`) instead — building the image on first use and
clearing any stale name conflict — use `docker compose up -d --build` and stop it
with `docker compose down`. The legacy `./run-omd-mcp.sh` launcher is also
available.

**Refreshing the index.** The container index is rebuilt during each Docker
build. PyTorch collections are skipped by default; set
`INCLUDE_PYTORCH=1` to fetch and index both large collections. To regenerate
the local development index:

```sh
uv run src/build_manifest.py
uv run src/ingest.py
```

`corpus.catalog.json` is the tracked source catalog. `corpus.json` is generated
from it and ignored by Git. The steps below use uv directly and remain the
developer path.

Install Python 3.11+ and [uv](https://docs.astral.sh/uv/getting-started/installation/).
Clone this repository, open it in VS Code, and run in its terminal:

```sh
uv sync
uv run src/fetch_weather.py --only grib2io
uv run src/ingest.py
uv run src/build_embeddings.py
```

The bundled sources let you index without downloading manuals again; fetching
grib2io documentation and downloading the compact embedding model
require internet access. Python package installation also requires internet
access. `build_embeddings.py` adds the local semantic index alongside FTS5;
search continues to use FTS5 if vectors have not been generated. No ESMF build
is needed for indexing.

For a local development index with PyTorch collections, run
`uv run src/fetch_pytorch.py` before `uv run src/ingest.py`.

Start **omd** from `.vscode/mcp.json` or `MCP: List Servers` (Copilot), or
register it with `claude mcp add` as above (Claude Code). In Copilot Agent mode,
enable its tools; to select a specific tool, type `#` and select it from
Copilot autocomplete. In Claude Code, name the tool in your prompt or let the
agent choose; tools appear as `mcp__omd__<tool>`. Try:

> Use get_nuopc_context with focus driver to inspect how NUOPC_DriverAddComp is
> used in ESMF 8.9.1. Read all applicable API overloads and the complete example
> routines before suggesting changes to my driver. Cite the sections and lines.

For a cap:

> Use get_nuopc_context with focus cap to check my initialization and field
> advertisement/realization. Read the API and lifecycle sections plus release
> examples. Inspect my existing cap before editing; compile and run its tests.

The agent still uses its selected model. Retrieved excerpts can be transmitted
as part of the agent's context; this is not an offline coding-agent workflow.

## Use in your actual model repository

The included `${workspaceFolder}` configuration assumes this MCP project itself
is open. When working on your model, add the server to **your model's**
configuration, preserving its existing servers.

**GitHub Copilot** — merge the following into your model's `.vscode/mcp.json`:

```json
{
  "servers": {
    "omd": {
      "type": "stdio",
      "command": "docker",
      "args": ["run", "-i", "--rm", "--read-only", "--pull=never", "--memory=512m", "omd-mcp"]
    }
  }
}
```

**Claude Code** — merge the following into your model's `.mcp.json` (or register
the server once with `--scope user` as shown in Quick start):

```json
{
  "mcpServers": {
    "omd": {
      "type": "stdio",
      "command": "docker",
      "args": ["run", "-i", "--rm", "--read-only", "--pull=never", "--memory=512m", "omd-mcp"]
    }
  }
}
```

Claude Code asks you to approve project-scoped servers the first time it loads
them. A project entry named `omd` takes precedence over a user-scope entry of
the same name.

The image must be built from this repository first (tag it on the target
machine with `docker build -t omd-mcp /absolute/path/to/docs-mcp`), then
any workspace can point its configuration at the tag. `docker` must be on the
client's PATH; restart VS Code after installation. The client launches the
stdio container; there is no browser endpoint or separate manual server startup
step. The uv `command`/`args` form still works for developers who prefer a
local Python env.

Merge `.github/copilot-instructions.md` into the corresponding file in your model
repository (Copilot), or into your repository's `CLAUDE.md` (Claude Code). This
is important: instructions inside this MCP project alone do not become
repository instructions for another workspace. They direct the agent to
retrieve authoritative evidence, compare overloads, check lifecycle assumptions,
and run your project's build/tests. Instructions steer behavior; they cannot
force the agent to comply or guarantee correct code.

## Add your cap and driver code

Append an entry to `corpus.catalog.json`'s `sources` array:

```json
{
  "name": "my-model",
  "path": "/absolute/path/to/my-model/caps-and-driver",
  "version": "8.9.1",
  "kind": "application",
  "version_basis": "Application targets ESMF 8.9.1; validate with project builds and tests"
}
```

Use a narrow directory containing the cap, driver and relevant configurations;
add additional entries for separate directories/files. Then rerun:

```sh
uv run src/ingest.py
```

Files are snapshotted into the index, not read live during tool calls. Re-ingest
after edits. The agent should inspect current workspace files directly as well.
The application version label is your declaration, not proof of compatibility.
No application files are included in the supplied corpus.

Supported inputs: HTML/RST/Markdown manuals, free-form Fortran source, whole-file C++
examples, text and YAML,
`.rc`/`.mk`, Makefiles and CMakeLists.txt, C sources, shell scripts, CMake files,
`.config`/`.cfg`/`.runconfig` run configurations, Julia, and CCPP `.inc`/`.meta`
fragments; bare `README` files are indexed by name. Configurations and unrecognized source
syntax retain a full-file record. A separate `corpus.example.json` shows custom
manifest entries. Paths are relative to the manifest location or absolute.

## Tools

| Tool | Purpose |
| --- | --- |
| `get_nuopc_context(query, focus, limit)` | Separate results for manuals, lifecycle references, release examples and application code; focus `cap`, `driver` or `both` |
| `search_docs(query, limit, version, library)` | Discover official/manual sections; exact API names receive heading priority |
| `search_code(query, kind, limit, version, library)` | Find routines/files; kind `example`, `application` or `implementation` |
| `get_section(section_id, offset, max_characters, include_subsections)` | Read a complete section and its nested subsections, with explicit pagination |
| `get_routine(routine_id, offset, max_characters)` | Read original routine/file text, source lines, module context and provenance |
| `get_kokkos_context(query, library, limit)` | Separate core and Kernels documentation results; library `kokkos`, `kokkos-kernels` or `both` |
| `get_pytorch_context(query, library, limit)` | Separate PyTorch 2.14 and PyTorch Forecasting 1.0.0 results; library `pytorch`, `pytorch-forecasting` or `both` |
| `get_nws_context(query, limit)` | NWS/WCOSS production-standards sections (env vars, file naming, delivery utilities); pinned 11.0.0 snapshot |
| `get_jedi_context(query, limit)` | JEDI data assimilation documentation; rolling develop snapshot |
| `get_ccpp_context(query, limit)` | CCPP physics-framework documentation and included scheme-template guidance; rolling main snapshot |
| `get_ccpp_scm_context(query, limit)` | CCPP Single Column Model (SCM) technical guide documentation; rolling main snapshot |
| `list_collections()` | List available library/version collections and counts |
| `list_sources()` | Inspect indexed sources, versions and evidence categories |

Search returns discovery excerpts capped at 1,800 characters. The agent must
fetch the selected sections/routines to implement from them. Parent documentation
sections include their children when `include_subsections=true`. Source routine
records identify their containing file with `parent`; retrieve that ID to inspect
imports, declarations, registration, other routines and calling context.

Fortran routine titles include the module name, for example `DRIVER::SetServices`,
to distinguish identically named model/driver routines. Module preambles are
returned as `provenance.module_context`; the complete file is always available.

Long results use `next_offset`; follow it until null. This is explicit pagination,
not silent truncation. `complete=true` means the entire unit fit in that response;
if multiple responses are needed, concatenate them in offset order. The full text
is indexed even when an excerpt/paginated result contains only part of it.
Documentation citations use release URLs and section anchors, not PDF pages.
Code citations use file paths and line ranges, plus commit-specific source URLs.

ESMF remains restricted to **8.9.1**. Every collection uses its explicit
release or documentation snapshot label; every result identifies its library
and version. Searches default to library `esmf`. For any library, an omitted
version selects its sole indexed version or requires a choice if there are
several. The default
index is `data/nuopc.sqlite3`; override it via `ingest.py --db PATH` and the server's
`DOCS_MCP_DB` environment variable. Re-ingest when upgrading this version because the index schema now includes
library scope. There is no embedding dependency. SQLite FTS5
provides keyword retrieval with title weighting and exact API-heading priority.
Natural-language queries work best when they include concrete APIs/lifecycle terms.

## Refreshing a collection

Each fetcher performs network access only when explicitly run, verifies the
pinned checkout or documentation path, and rewrites `corpus.catalog.json`.
`ingest.py` generates `corpus.json` and rebuilds the index. Refreshing one
collection preserves the others' entries, and a
fetcher refuses to silently overwrite custom entries — save those separately
and merge them back.

ESMF **8.9.1** manuals, examples and source:

```sh
uv run src/fetch_corpus.py
uv run src/ingest.py
```

It downloads only the four pinned 8.9.1 manual trees, clones ESMF tag v8.9.1,
checks the exact commit/clean state, and copies NUOPC examples and source. It never
fetches development HEAD or silently substitutes another release. Git is needed
for this operation. Downloads are staged; download failures leave the prior
corpus and index intact. Refresh performs file replacement once staging succeeds;
a disk failure during replacement may require rerunning the fetcher.

If you already have a clean release checkout:

```sh
uv run src/fetch_corpus.py --esmf-repo /path/to/esmf-v8.9.1
```

To override the pinned prototypes checkout as well:

```sh
uv run src/fetch_corpus.py --esmf-repo /path/to/esmf-v8.9.1 --protos-repo /path/to/nuopc-app-prototypes
```

Use `--skip-manuals` to reuse the cached manual directories. The fetcher refuses
to overwrite a manifest containing custom entries. Save your custom entries
separately, refresh official sources, then merge them back and re-ingest.

Kokkos core docs and Kernels release docs (requires Git and internet):

```sh
uv run src/fetch_kokkos.py          # reproduce the pinned sources
uv run src/fetch_kokkos.py --latest # newest core docs and latest stable Kernels
uv run src/ingest.py
```

NWS-HPC standards and JEDI docs (requires Git and internet):

```sh
uv run src/fetch_standards.py          # reproduce the pinned sources
uv run src/fetch_standards.py --ccpp-repo /path/to/ccpp-doc
uv run src/fetch_standards.py --latest # newest NWS release tag, current JEDI develop and current CCPP main
uv run src/ingest.py
```

Optional PyTorch and PyTorch Forecasting docs (requires internet; fetched from
the version-pinned documentation paths):

```sh
uv run src/fetch_pytorch.py
uv run src/ingest.py
```

Weather and workflow docs — Dask, dask-jobqueue, ecFlow, UFS Weather Model,
CICE, FV3, MPAS and RDHPCS git snapshots, plus the MOM6, uwtools and FMS site crawls
(requires Git and internet):

```sh
uv run src/fetch_weather.py              # fetch any collection not yet acquired
uv run src/fetch_weather.py --latest     # re-fetch all to newest tag/branch (re-crawls MOM6)
uv run src/fetch_weather.py --only mom6  # acquire MOM6 only if its corpus is missing
uv run src/fetch_weather.py --only uwtools,fms  # acquire the uwtools and FMS site crawls
uv run src/ingest.py
```

MOM6 is crawled from `https://mom6.readthedocs.io/en/main/` during the Docker
build because its Doxygen API reference exists only on the rendered site. uwtools
(`https://uwtools.readthedocs.io/en/main/`) and FMS
(`https://noaa-gfdl.github.io/FMS/`) are crawled the same way, for their Sphinx
autodoc and Doxygen API references. Read the Docs publishes no htmlzip for
uwtools and GitHub Pages publishes none for FMS, so both are crawled page by
page. The FMS site is rebuilt only when a release is published, so its `2026.03`
label describes the release observed at pin time; a fresh crawl after a newer
release (for example in a clean Docker build) would index that release's pages
under the same label until the pin is updated. The
other collections are bundled sources or fetched from pinned releases.
`weather-lock.json` records every pin. MPAS documentation comes from the
separate `MPAS-Dev/MPAS-Documents` repository (the authoritative docs repo,
LaTeX-based; the model repo's `docs/` is a stub). FV3's Jupyter notebooks are
not indexable and are excluded; the LaTeX technical guide and Fortran examples
are included.

A refresh is **idempotent**: any library already recorded in `weather-lock.json`
with a populated `corpus/` tree and a catalog entry is skipped, so re-running the
fetcher (or rebuilding Docker from a working tree) does not re-hit the network.
The MOM6 and uwtools sites are Read-the-Docs crawls that the platform throttles
aggressively,
so this reuse matters; pass `--latest` to force a fresh crawl. The crawl paces
each request (2s, 2 workers) and waits out rate-limit windows rather than dying
on them.

For Git-backed collections, `--latest` records new commits/version labels in
the lock file; it never happens automatically. PyTorch documentation remains
fixed to the configured versioned site paths and is fetched only when requested.
Ingestion rebuilds SQLite in a transaction: failed imports preserve the previous
index. Empty sources and wrong-version entries are rejected. Stable IDs depend
on source name, title, location and content; re-search after a rebuild changes IDs.
There is no automatic folder watcher.

## Validation and limits

```sh
uv run python -m unittest discover -s tests -t .
uv run python -m tests.smoke_mcp
uv run python -m unittest tests.smoke_docker   # requires: docker build -t omd-mcp .
uvx pre-commit run --all-files                 # ruff, spell-check and whitespace
```

Tests cover section/subsection boundaries, module-qualified/nested routines,
source context, full-text pagination, version/source-kind filtering, stable IDs,
invalid requests and rollback. Regression tests against the actual bundled
manuals check signatures, arguments, overload discovery and release URLs for
NUOPC_CompSpecialize, NUOPC_DriverAddComp and NUOPC_Advertise. Real example searches
check driver registration and cap labels against the pinned source commit, and
regression coverage now pins prototype discoverability plus CCPP included-code
and auxiliary-file handling.
Further tests cover collection/version isolation across all twenty libraries,
Markdown, RST and LaTeX parsing, included-code retrieval, fetcher helpers, and real
documentation from the Kokkos, NWS, JEDI and CCPP collections. Offline tests also
cover hybrid semantic search and the embedding build with a stub encoder, and check
that `LIBRARIES`, the catalog, the lock files, the `search_docs` description and this
README agree whenever a collection is added.
The smoke test exercises all thirteen tools through a real MCP stdio client/server;
`tests.smoke_docker` replays the same calls inside the built image.

GitHub Actions (`.github/workflows/ci.yml`) runs the first two commands and the
pre-commit hooks on every pull request. The Docker smoke test
(`.github/workflows/docker-smoke.yml`) runs weekly and on demand instead, because
the image build fetches documentation from external sites; it can also be started
with PyTorch included, and its PyTorch assertions apply only to images that have
it. Run `uvx pre-commit install` once to run the hooks on each commit. They skip
`corpus/`, which is vendored documentation that must stay byte-exact.

This validates retrieval, **not ESMF compilation, MPI execution, scientific
correctness, or an improvement in agent-generated code**. Those need evaluation
with your application and tests. The parser is a conservative routine scanner,
not a Fortran compiler: unusual prefixes, fixed-form syntax, bare END statements,
preprocessor branches and includes may need the full-file record. It does not
expand includes or infer a call graph. Manual diagrams and image-rendered
formulas are not extracted; consult the original linked pages when needed. No lifecycle rules are invented or hardcoded
as API facts; lifecycle references are retrieved from manuals.

All indexed text is stored locally. Tools are read-only and do not compile code,
run tests, edit your repository or access the network. The coding agent performs
those programming actions in your workspace, under its normal controls. Your
source and index may contain confidential code; keep them protected accordingly.

## Sources

- [ESMF release documentation](https://earthsystemmodeling.org/static/releases.html)
- [8.9.1 NUOPC reference](https://earthsystemmodeling.org/docs/release/ESMF_8_9_1/NUOPC_refdoc/)
- [8.9.1 Building a NUOPC Model](https://earthsystemmodeling.org/docs/release/ESMF_8_9_1/NUOPC_howtodoc/)
- [8.9.1 Fortran reference](https://earthsystemmodeling.org/docs/release/ESMF_8_9_1/ESMF_refdoc/)
- [8.9.1 C reference](https://earthsystemmodeling.org/docs/release/ESMF_8_9_1/ESMC_crefdoc/)
- [Pinned ESMF source](https://github.com/esmf-org/esmf/tree/bd03a249df907464fdad91b7c43985dedbc472c7)
- [VS Code MCP configuration](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
- [Claude Code MCP documentation](https://docs.claude.com/en/docs/claude-code/mcp)

- [Kokkos releases](https://github.com/kokkos/kokkos/releases)
- [Kokkos documentation](https://kokkos.org/kokkos-core-wiki/)
- [Kokkos Kernels releases](https://github.com/kokkos/kokkos-kernels/releases)
- [Kokkos Kernels documentation](https://kokkos.org/kokkos-kernels/docs/)
- [NWS HPC standards](https://nws-hpc-standards.readthedocs.io/en/stable/) — [source](https://github.com/NCO-HPC/nws-hpc-standards)
- [JEDI documentation](https://jcsda-jedi-docs.readthedocs-hosted.com/en/latest/) — [source](https://github.com/JCSDA/jedi-docs)
- [CCPP documentation](https://ccpp-doc.readthedocs.io/en/latest/) — [source](https://github.com/NCAR/ccpp-doc)
- [CCPP-SCM documentation](https://ccpp-scm.readthedocs.io/en/latest/) — [source](https://github.com/NCAR/ccpp-scm)
- [NUOPC application prototypes](https://github.com/esmf-org/nuopc-app-prototypes/tree/patch/8.9.1)
- [uwtools documentation](https://uwtools.readthedocs.io/en/main/) — [source](https://github.com/ufs-community/uwtools)
- [FMS documentation](https://noaa-gfdl.github.io/FMS/) — [source](https://github.com/NOAA-GFDL/FMS)
- [RDHPCS documentation](https://docs.rdhpcs.noaa.gov/) — [source](https://github.com/NOAA-RDHPCS/noaa-rdhpcs.github.io)

## DISCLAIMER

Generative AI tools are used to assist with developing this code. The code has been reviewed, edited, and validated by NWS staff.
