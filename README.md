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

AI sessions: read `CONVENTIONS.md` §0 and resolve the assigned stream here. **LOG is the default continuity mode for every registered local stream, on first authorized participation.** No empty logs are required for inactive streams. Resolve current role and live sources before writing; prior entries and logs are operational memory, not scientific authority.

For a local row with key `<key>` and identity code `<CODE>`, use shared ref `stream/<key>/live`, and the highest-numbered `records/<key>/<CODE>_STREAM_NNNN.md` (start 0001). For COLAB retain ref `chatgpt/colab-stream-20261201`, stem `COLAB_STREAM_` and identity code CLB. Do not rename or delete established shared refs. Follow §0 for safe first initialization and resumption. The route column is bootstrap material, not a second ongoing memory system; existing notes may lag. Only the assigned owners initialize their stream; no scientific status changes.

Identity codes are fixed uppercase ASCII alphanumerics (`[A-Z0-9]+`); stream names and aliases are navigation only. Programme (`PROG`) has its own operational log; its authorized Atlas-team roles remain unchanged. Do not duplicate Programme work in the ATLAS log; cross-reference when needed.

| Stream / alias | Identity code | Key | Bootstrap route when needed |
|---|---|---|---|
| Collaboration / COLAB | CLB | colab | Existing shared ref (see above) |
| Atlas | ATLAS | atlas | `records/atlas/ATLAS_COOWNER_SESSION_ORIENTATION.md` |
| Programme | PROG | programme | Atlas orientation (Programme lane); `records/programme/PROGRAMME_EDITORIAL_ASSIGNMENT_20261126.md` |
| Dyadic | DYAD | dyad | `records/dyad/DYAD_COOWNER_ENTRY_NOTE.md` |
| Triadic | TRIAD | triad | `records/triad/TRIAD_COOWNER_ENTRY_NOTE_20261030.md` |
| Genesis | GEN | gen | `records/gen/GEN_COOWNER_ENTRY_NOTE.md` |
| Discrete Genesis / TDR-G | TDRG | tdrg | `records/tdrg/TDRG_COOWNER_ENTRY_NOTE.md` |
| Relational Recognition | RECOG | recog | `records/recog/RECOG_COOWNER_ENTRY_NOTE.md` |
| Dyadic Arithmetic Resonance | DZT | dzt | `records/dzt/DZT_COOWNER_SESSION_ORIENTATION.md` |
| Arithmetic Resonance and Zeta | AZ | az | `records/az/AZ_COOWNER_SESSION_ORIENTATION.md` |
| UVM / OPEN-M | UVM | uvm | `records/uvm/UVM_COOWNER_SESSION_ORIENTATION.md` |
| Number Genesis | NUMGEN | numgen | `records/numgen/NUMGEN_COOWNER_ENTRY_NOTE.md` |
| Ontological Foundations | OFN | ofn | `records/ofn/OFN_COOWNER_ENTRY_NOTE.md` |
| Representation Registry | RRF | rrf | `records/rrf/RRF_COOWNER_SESSION_ORIENTATION.md` |
| Relational Emergence Registry | RER | rer | `records/rer/RER_COOWNER_SESSION_ORIENTATION.md` |
| ER-2B | ER2B | er2b | Verified BASELINE / existing records and owner assignment |
| Model Selection | FMS | fms | Verified BASELINE / existing records and owner assignment |
| Methodology | METH | methodology | Verified BASELINE / existing records and owner assignment |
| Legacy | LEGACY | legacy | Verified BASELINE / existing records and owner assignment |
| Pre-Legacy | PREL | prelegacy | Verified BASELINE / existing records and owner assignment |

**Other repositories.** LIT → [rtg-lit](https://github.com/MustafaAksu/rtg-lit) (private), local README/CONVENTIONS and §8 disclosure rules. Satellite studies (e.g. HCG, HHO, COIL) and SAT repository maintenance → [rtg-sat](https://github.com/MustafaAksu/rtg-sat), local README/CONVENTIONS and REGISTRY. Use LOG only under the governing local rules on main; this table does not grant cross-repository permission or move any private log to a public repository.

Coverage of named routes is not a claim that every stream is active, adopted or accessible. New or unresolved stream names must be resolved from verified local registry/owner assignment (or ask the PI); do not guess a key or create an unregistered route. Dated `*_OWNER_ENTRY_NOTE_INBOX_*` files are closed-round history, not entry points.
