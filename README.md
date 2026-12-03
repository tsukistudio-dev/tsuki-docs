# Tsuki Docs

A native, open-source word processor by **Tsuki Studio**, written in Rust. It is a fork of
[WordCraft](https://github.com/storytold/wordcraft) (MIT OR Apache-2.0), aimed at being a
trustworthy alternative to Microsoft Word for real documents. Not affiliated with Microsoft.

Status: early work in progress. See [PROJECT_STATUS.md](PROJECT_STATUS.md) for what is verified,
[MASTER_REQUIREMENTS.md](MASTER_REQUIREMENTS.md) for the full specification,
[USER_FEEDBACK.md](USER_FEEDBACK.md) for upstream issues we track, and
[KNOWN_LIMITATIONS.md](KNOWN_LIMITATIONS.md) for what does not work yet. The original upstream
README is kept in [docs/UPSTREAM_README.md](docs/UPSTREAM_README.md).

Build: `cargo build --release -p wordcraft -p wordcraft-cli` (Rust 1.95+). Windows builds are
produced by GitHub Actions on this repository (see [BUILD_GUIDE.md](BUILD_GUIDE.md)).

Licenses: MIT OR Apache-2.0. Upstream copyright notices are preserved in LICENSE-MIT,
LICENSE-APACHE, NOTICE and ATTRIBUTION.md. See [LICENSES.md](LICENSES.md).
