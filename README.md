# rtg-corpus

The working corpus of **RTG — Relational Time Geometry**: the canonical study ledgers (DSNs), their release records and evidence, and the cross-stream State Atlas.

Principal investigator: Mustafa Aksu. Collaborators: Claude, ChatGPT, Gemini, Grok (AI-Lab).
Earlier archive: Zenodo DOI 10.5281/zenodo.17568897.

## Layout

| Path | Content |
|---|---|
| `dsn/` | Current canonical DSNs and the DSN Methodology. **One file per study, fixed filename, no version number in the name.** The version is in the file header and in the git tag. |
| `noncanonical/` | Adopted or working registries and studies that are explicitly noncanonical (RER, ER-2B, FMS). Same fixed-name rule. |
| `records/<study>/` | Release records, advisory/disposition/closeout notes, notices. |
| `evidence/<study>/` | Scripts and certificates (`scripts/`), small per-release outputs (`<version>/`), frozen evidence packages. |
| `atlas/` | RTG State Atlas (AI-oriented relational map of all DSNs) and its method. |
| `pipes/<STREAM>/` | Cross-stream inboxes (`pipes/README.md`), including `pipes/LIT/` for requests to the literature corpus (`CONVENTIONS.md` §8). |
| `tools/` | Lint and release/compaction checkers. |
| `BASELINE.md` | Which files are in the repository, their verified hashes, and which are still pending. |

## How history works here

- Each adopted DSN release is a commit on `main` and an annotated tag `<study>-v<version>`, e.g. `dyad-v6.4.20`.
- Earlier versions are retrieved from git, e.g. `git show dyad-v6.4.19:dsn/RTG_DYADIC_OSCILLATOR_DSN.md`. The live file therefore carries current state only; it does not need inline history or long *Supersedes* lists.
- Files are stored byte-exact (`.gitattributes`: `* -text`), so a file's SHA-256 in this repository equals the SHA-256 recorded in its release record.
- A file enters the repository only after its SHA-256 has been checked against an owner record, or it is marked otherwise in `BASELINE.md`.

## Status labels

Documents keep their own DSN status (DRAFT, ADOPTED, …). Working notes are marked SESSION / NONCANONICAL in their headers. Presence in this repository is not adoption.

See `CONVENTIONS.md` for how a stream works here: the live file, releases, evidence, uploads and notices.

## Session entry

AI sessions: read this table and `CONVENTIONS.md` §0, then the route for your assigned stream. Mode LOG = shared stream log; ENTRY = co-owner entry note under §9, used as navigation: re-resolve the current tag, release record, PRs, queue and your actual role before resuming. Coverage is partial: a stream missing here is not a missing stream; use a verified local entry, `BASELINE.md` or its pipe if one exists, and ask the PI only if stream, role or route stays unresolved. Code is the identity code; it need not equal a pipe key.

| Stream | Code | Repository | Mode | Route |
|---|---|---|---|---|
| Collaboration | COLAB (CLB) | rtg-corpus | LOG | ref `chatgpt/colab-stream-20261201`, highest `records/colab/COLAB_STREAM_NNNN.md` |
| Atlas | ATLAS | rtg-corpus | ENTRY | `records/atlas/ATLAS_COOWNER_SESSION_ORIENTATION.md` |
| Programme | PROG | rtg-corpus | ENTRY | via Atlas orientation; roles in `records/programme/PROGRAMME_EDITORIAL_ASSIGNMENT_20261126.md` |
| Dyadic | DYAD | rtg-corpus | ENTRY | `records/dyad/DYAD_COOWNER_ENTRY_NOTE.md` |
| Triadic | TRIAD | rtg-corpus | ENTRY | `records/triad/TRIAD_COOWNER_ENTRY_NOTE_20261030.md` |
| Genesis | GEN | rtg-corpus | ENTRY | `records/gen/GEN_COOWNER_ENTRY_NOTE.md` |
| TDRG | TDRG | rtg-corpus | ENTRY | `records/tdrg/TDRG_COOWNER_ENTRY_NOTE.md` |
| RECOG | RECOG | rtg-corpus | ENTRY | `records/recog/RECOG_COOWNER_ENTRY_NOTE.md` |
| DZT | DZT | rtg-corpus | ENTRY | `records/dzt/DZT_COOWNER_SESSION_ORIENTATION.md` |
| AZ | AZ | rtg-corpus | ENTRY | `records/az/AZ_COOWNER_SESSION_ORIENTATION.md` |
| UVM / OPEN-M | UVM | rtg-corpus | ENTRY | `records/uvm/UVM_COOWNER_SESSION_ORIENTATION.md` |
| NUMGEN | NUMGEN | rtg-corpus | ENTRY | `records/numgen/NUMGEN_COOWNER_ENTRY_NOTE.md` |
| Ontological Foundations | OFN | rtg-corpus | ENTRY | `records/ofn/OFN_COOWNER_ENTRY_NOTE.md` |
| RRF | RRF | rtg-corpus | ENTRY | `records/rrf/RRF_COOWNER_SESSION_ORIENTATION.md` |
| RER | RER | rtg-corpus | ENTRY | `records/rer/RER_COOWNER_SESSION_ORIENTATION.md` |
| Literature | LIT | rtg-lit (private) | ENTRY | `records/lit/LIT_COOWNER_ENTRY_NOTE.md` in rtg-lit; §8 disclosure rules; access may be unavailable: UNVERIFIED |

Dated `*_OWNER_ENTRY_NOTE_INBOX_*` files are closed-round history, not entry points.
