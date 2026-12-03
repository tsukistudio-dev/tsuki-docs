# Architecture (Tsuki Docs)

Tsuki Docs is a fork of WordCraft; upstream architecture docs are authoritative:
docs/architecture.md, docs/adr/, docs/specs/.

Shape at baseline (f3d88f5):
- apps/wordcraft: desktop app (egui UI, native Windows/macOS/Linux/BSD)
- apps/wordcraft-cli: CLI + MCP automation server (confined by roots, see MCP_SECURITY_REPORT.md)
- apps/wordcraft-web: WebAssembly build
- crates/: doc (document model), docx (OOXML import/export), docbin, layout (pagination),
  render, fonts, formats, engine, mcp, pdf, ui-egui, validate, geom, zotero, control-key
- Shared parsers/codecs live in storytold/craft-libs (pinned rev); i18n data in craft-i18n
  (craft-i18n.rev); fonts embedded from craft-fonts at build time.

Tsuki Docs keeps this architecture. Changes are layered: branding commits separate from
compatibility fixes separate from security fixes (UPSTREAM_SYNC.md).
