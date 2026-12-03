# Feature parity matrix

Legend: Done+verified / Implemented-untested / Partial / Preserved-not-editable /
Unsupported / External-service-dependent / Planned.
"WordCraft baseline" rows cite upstream's own measured docs (docs/gaps.md ranked list of
2026-11-04, docs/file-format-parity.md, docs/layout-parity.md, docs/localization-parity.md).
Tsuki Docs claims are only marked verified with test evidence. No overall compatibility
percentage is given (spec section 63). A visible ribbon command does not count as complete.

| Area | Word 365 | WordCraft baseline (upstream-measured) | Tsuki Docs | Evidence |
|---|---|---|---|---|
| DOCX compatibility | reference | Partial+untested on real-world files: no real-world corpus; round-trip runner exists (`cargo xtask docx-corpus`) but no Word page-by-page comparison done (gap 1) | Better on structure, unchanged on Word comparison: a real-shaped corpus now exists and is held in CI (ten stress documents plus four Arabic ones, validated and round-tripped), and `ROUNDTRIP_AUDIT.md` records what that does and does not prove. No Word page-by-page comparison yet. | `crates/validate/corpus`, `crates/docx/tests/it/corpus_roundtrip.rs`, `ROUNDTRIP_AUDIT.md` |
| Pagination | reference | Partial: differs from Word; Aptos has no metric-matched substitute; legacy compat options partial; no page-by-page harness (gap 4) | = baseline | docs/gaps.md rank 4 |
| Typography | reference | Partial: font substitution without metric match for Aptos; East Asian typography landed (phonetic guide, enclose, grid, vertical text) | = baseline | docs/gaps.md ranks 4, 17 |
| Editing | reference | Largely implemented; broken shape tool reported open (#142); drag-and-drop text move missing | = baseline | docs/gaps.md ranks 3, 5 |
| Styles | reference | Implemented incl. tracked style property changes (#2697) | = baseline | docs/gaps.md rank 5 |
| Tables | reference | Implemented; RTL tables landed (#362) | = baseline | docs/gaps.md rank 16 |
| Images | reference | Implemented; unmovable-images report closed via #1313 | = baseline | docs/gaps.md rank 3 |
| Floating objects | reference | Partial: rotated text-box editing, shape effects, connector routing gaps (gap 10) | = baseline | docs/gaps.md rank 10 |
| References | reference | Partial: Zotero landed (#189), Word Sources.xml import (#2640); no EndNote/Mendeley (gap 15) | = baseline | docs/gaps.md rank 15 |
| Track Changes | reference | Implemented incl. moves (#400) and formatting revisions (#41) | = baseline | docs/gaps.md rank 5 |
| Comments | reference | Implemented (modern + RTF comments #1053) | = baseline | docs/gaps.md rank 19 |
| Mail Merge | reference | Partial: CSV/typed lists/XLSX/ODS only; no Outlook/Access/DB sources, no email merge (gap 21) | = baseline | docs/gaps.md rank 21 |
| Proofing | reference | Partial: 10 languages with grammar (en, pl, pt, it, hr, tr, ru, cs, id, es); Arabic gets spelling+hyphenation only via language pack; no Arabic grammar (gap 8) | = baseline | docs/gaps.md rank 8 |
| Arabic / RTL | reference | Partial: mirrored Arabic UI landed (#1195), RTL tables/sections (#362), bidi fixes; open: kashida, RTL in HTML/ODT/RTF pending merge (#2695), 6 older RTL reports to re-verify incl. #66 (gap 16) | Baseline plus a test base: four Arabic document fixtures (report, letter, RTL table, mixed Arabic/English) are read and saved by tests and validated in CI, and `RTL_COMPATIBILITY.md` states what is verified (document direction, sections, tables, both numbering formats, RLM/LRM) and what is not (kashida, Arabic-Indic rendering by our renderer, mirrored UI automation). The six older reports are still unverified. | `crates/validate/corpus/rtl`, `crates/docx/tests/it/rtl_documents.rs`, `RTL_COMPATIBILITY.md` |
| Interface languages | reference | 28 languages; hi, id, pt-PT missing; ~5% of strings English in translated catalogs (gap 11); Arabic UI switching reported broken by user (#56, open) | = baseline | docs/gaps.md rank 11, issue #56 |
| Printing | reference | Partial: print via craft-print with copies/collation/duplex/grayscale; driver tray/options remain; N-up and booklets print-only (gap 6) | = baseline | docs/gaps.md rank 6 |
| PDF export | reference | Implemented; Arabic/Hebrew copy+search fixed (#1383) | = baseline | docs/gaps.md rank 16 |
| Macros (VBA) | reference | Preserved-not-editable: macros preserved in DOCM, no execution (gap 22) | = baseline | docs/gaps.md rank 22 |
| Automation (CLI/MCP) | n/a | Implemented, confined by default at HEAD (mcp refuses start without roots, #7124; --connect refused) | = baseline | MCP_SECURITY_REPORT.md |
| Security | reference | Improved at HEAD for automation; encrypted OOXML opens (agile+Standard); AES-header .doc refused with message (gap 9) | = baseline, audited: every agent-facing entry point checked, the one unconfined surface (desktop control channel) reachable only by the user's own account, no agent path attaches to it | `MCP_SECURITY_REPORT.md` |
| Charts / SmartArt editing | reference | Partial: editing Word charts/SmartArt limited (gap 13) | = baseline | docs/gaps.md rank 13 |
| Equations | reference | Implemented; ink equations missing; paste-to-Word-as-editable unconfirmed (#816/#1297) | = baseline | docs/gaps.md rank 29 |
| Stability | reference | Open field crashes: Intel UHD startup (#170), macOS 12.7.6 Intel (#979), Thai font freeze (#59), font selector freeze (#31) | = baseline | docs/gaps.md rank 3 |
| Keyboard shortcuts | reference | Partial: 158/250 of Word's defaults on Windows/Linux (gap 24) | = baseline | docs/gaps.md rank 24 |
| Large-doc performance | reference | Unmeasured (500+ pages) (gap 20) | = baseline | docs/gaps.md rank 20 |
| AI assistant | reference | Unsupported by design upstream (gap 25); optional, local-first AI is a Tsuki Docs Phase 5 item | Planned | spec section 47 |
