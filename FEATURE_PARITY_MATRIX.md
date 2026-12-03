# Feature parity matrix

Legend: Done+verified / Implemented-untested / Partial / Preserved-not-editable /
Unsupported / External-service-dependent / Planned.

First assessment is pending the baseline build and the audit of docs/gaps.md,
docs/file-format-parity.md, docs/layout-parity.md and docs/ui-parity.md. Upstream's measured
claims are copied with their source; Tsuki Docs claims are only marked verified with test
evidence. No overall compatibility percentage is given (spec section 63).

| Area | Word 365 | WordCraft baseline | Tsuki Docs | Evidence |
|---|---|---|---|---|
| DOCX compatibility | reference | pending audit | = baseline | docs/file-format-parity.md |
| Pagination | reference | pending audit | = baseline | docs/layout-parity.md |
| Typography | reference | pending audit | = baseline | - |
| Editing | reference | pending audit | = baseline | - |
| Styles | reference | pending audit | = baseline | - |
| Tables | reference | pending audit | = baseline | - |
| Images | reference | pending audit | = baseline | - |
| Floating objects | reference | pending audit | = baseline | - |
| References | reference | pending audit | = baseline | - |
| Track Changes | reference | pending audit | = baseline | - |
| Comments | reference | pending audit | = baseline | - |
| Mail Merge | reference | pending audit | = baseline | - |
| Proofing | reference | pending audit (#56 open) | = baseline | - |
| Arabic / RTL | reference | partial (#66 open) | = baseline | docs/localization-parity.md |
| Printing | reference | pending audit | = baseline | - |
| PDF export | reference | pending audit | = baseline | - |
| Macros | reference | preservation only | = baseline | - |
| Automation (CLI/MCP) | n/a | confined by default at HEAD | = baseline | MCP_SECURITY_REPORT.md |
| Security | reference | pending audit | = baseline | - |
