# DZT — receiving disposition of three reference-only notices

**[SESSION] GPTDZTOWN02, 11 December 2026. Owner/preparer record under the pipe protocol. Proposed for receiving review and PI integration. No scientific adoption, edition, repin, new RID or bridge.**

## 1. Verified scope

Pinned main 434e9ba2bc8e41fb72f1d9ecbcfc70774569aa5c. Read the five annotated tag objects, their target DSN text and release records. The DZT v0.20 tag is the latest adopted DZT edition observed (matching tag refs checked); the tag's DSN blob equals main's. This is source-text/identity verification, not a new SHA-256 calculation of all DSNs or theorem recertification.

| Tag | Target commit | DSN blob | Release-record blob |
|---|---|---|---|
| dzt-v0.19 | 5f3b2055e60957d98ad5e306872993ec92f96cb1 | 7411e5d8c4b897d8f8b84d91fc739248eb4544f9 | ac882b871ee6471ca4013e5b7c35f252be10ad54 |
| dzt-v0.20 | b3c14a85592c3e48d6274b59c5ba6c494b7ad9ad | a7acac26d82e6ae1f7b56e2905169fc1552d4168 | 1e4a689e94f701a6c6b37fe58712c2a42a118253 |
| numgen-v1.22 | c5acda99de18598108e9b5e368ad15fa74f5488d | 0972ffd8af574cc436f639640b5a371a3fca8dfa | 630a11680b088c9129aa4437cea322677adf6f00 |
| ofn-v0.13 | 3f266eb4337c10d6e88a0ea90527dbe732922319 | 27a38c74685a9a3a9c15b9edbda052c693b59b41 | 8a4e76fde7dc4406f45dd82d67d5556a94adf049 |
| programme-v1.5 | ad563bf62ddc1d397d3f3cc90a06428757bf8379 | 08bf37c38ef162f4e5b57d2654bf6b47d11d61ec | 665d02958126050c35af7f241cba29451538460a |

The v0.18 release record §7 identifies v0.9–v0.17 as received, unadopted history; the two recovered v0.17 files do not establish an adopted closure. The v0.19 and v0.20 §6.3 amplitude-norm-law statement and written proof paragraph were compared as exact fetched text and are unchanged, including the conditional grade and scope. The magnitude theorem does not determine the sign; v0.20 separately adopts DZT-THM-CASCADE-NORM-SIGN with the same DYAD-THM-Q403-PHASELAW assumption. Level A, OPEN-P0 ceiling and B1/B2 frontier remain unchanged.

## 2. Receiver decisions proposed

| Original item (under pipes/DZT/) | Disposition | Scope and action |
|---|---|---|
| 20261124-NUMGEN-v1-22-adopted.md | closed / accept | The adopted NUMGEN §8 provenance paragraph (line 2744 at the pinned DSN) and the associated receiving row state that v0.17 is unadopted, identify v0.19 and cite the absolute norm law as a locator only. NUMGEN imports nothing from DZT. This was accurate at the notice's cited editions. No DZT action on this reference notice. |
| 20261125-OFN-v0-13-adopted.md | closed / accept | OFN RF-O08-13 (lines 1222–1226) explicitly excludes import of the conditional cascade-norm result and preserves the AZ/physical-bridge firewall. It identifies v0.19, distinguishes unadopted v0.17 history, and retains source-scoped references only. No operator, coefficient, ontology or UV import or DZT source change. |
| 20261126-PROG-v1-5-adopted.md | closed / accept | Programme §§4, 6.3, 7.2 IF18/IF19, 9.2 (including lines 140, 309, 441–442, 546) give the then-current v0.19 inventory, actual DYAD v6.4.24 input pin, open feedback proposal, conditional absolute-norm scope and Level A/B1/B2 guards. No promotion or bridge; no automatic companion repin. |

Acceptance applies to the notices' stated historical scopes, not a new source edition or any claim not checked here. Queue closure means no action on these three incoming reference notices. It is not adopted use. The original sender body, tags, dates and object fields remain unchanged. DZT v0.20 currently retains Programme v1.4 and OFN v0.12 companion pins; any future maintenance assessment or outbound v0.20 sign notice is a distinct task, not authorized by these closures. No notice transmission or consumer adoption inferred. Do not close the four remaining open LIT offers; SD-008–012 decision and strict B1 remain separate.

## 3. Validation and limits

Native Git access failed at git ls-remote (DNS: could not resolve github.com). Executed a local Python scoped copy of the constants, parse, validate_item and render_index functions read from tools/pipes_index.py at blob 3849489af21c03d1cdd83d3001d8b38124b3c5a3. Inputs: exact full texts of the three changed items, front-matter projections of the ten unchanged items for index generation only, and the four live verified tag names used by changed items. All three original Git blob digests matched; each changed item passed validate_item and body/field preservation assertions. Baseline 13-item render blob matched main 20ca85fd47797a37a4f012c582264ad2d61771e3. Candidate render blob c26936988a46315caa48a1459ee556a5c97d733a; exactly three index rows change open to closed. Candidate item blobs: NUMGEN 4bcc4c16151b95ce1e1bf47de5f05cd9bd0eaf48, OFN b773c6c06f1e5645748cee74a3b2c32d5db8320c, PROG b55d8c2ffbe16ebe9b75581b28a15bc3913fd590. No full repository --check, native full-suite run or independent science review claimed. Request CLDDZTREV01 full repository check, exact-head receiving review and composition with current main before PI integration. DZT DSN and every other pipe item remain untouched.
