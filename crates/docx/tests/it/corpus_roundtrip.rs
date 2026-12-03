//! Round-trip fidelity over whole documents rather than one property at a time.
//!
//! `roundtrip.rs` builds a document for each feature family and checks that family survives a save.
//! This test takes the files of the validate corpus instead: real-shaped packages that combine the
//! families at scale, plus the Arabic documents. Each is read, saved, read again, and the two reads
//! are compared on what the document says, so a save that quietly drops or reorders content fails
//! here even when every single-property test still passes.
//!
//! The stress-corpus files are generated (`gen_stress.py`), the Arabic ones by `gen_rtl.py`; both
//! are held byte for byte by `tools/tsuki_corpus_check.py` and `tools/tsuki_rtl_check.py`.

use std::collections::BTreeSet;

use wordcraft_doc::{Document, Table};

const FILES: &[&str] = &[
    "corpus/small-valid.docx",
    "corpus/monster.docx",
    "corpus/axis-comments.docx",
    "corpus/axis-fields-math.docx",
    "corpus/axis-media.docx",
    "corpus/axis-numbering.docx",
    "corpus/axis-revisions.docx",
    "corpus/axis-sections.docx",
    "corpus/axis-styles.docx",
    "corpus/axis-tables.docx",
    "rtl/rtl-report.docx",
    "rtl/rtl-letter.docx",
    "rtl/rtl-table-numbers.docx",
    "rtl/rtl-mixed-scripts.docx",
    "calibration/00-control.docx",
];

/// What the document says, as far as a save must preserve it.
struct Summary {
    texts: Vec<String>,
    tables: Vec<(usize, Vec<usize>)>,
    media: BTreeSet<String>,
    sections: usize,
}

fn summarize(d: &Document) -> Summary {
    let texts = d.body.iter().filter_map(|b| b.as_para()).map(|p| p.text.clone()).collect();
    let tables: Vec<(usize, Vec<usize>)> = d
        .body
        .iter()
        .filter_map(|b| b.as_table())
        .map(|t: &Table| (t.rows.len(), t.rows.iter().map(|r| r.cells.len()).collect()))
        .collect();
    Summary { texts, tables, media: d.media.keys().cloned().collect(), sections: d.sections().len() }
}

fn fixture(name: &str) -> Vec<u8> {
    let path = format!("{}/../validate/corpus/{name}", env!("CARGO_MANIFEST_DIR"));
    std::fs::read(&path).unwrap_or_else(|e| panic!("{path}: {e}"))
}

#[test]
fn every_corpus_document_survives_a_save() {
    for name in FILES {
        let first = wordcraft_docx::read(&fixture(name)).unwrap_or_else(|e| panic!("{name}: read: {e:?}"));
        let saved = wordcraft_docx::write(&first).unwrap_or_else(|e| panic!("{name}: write: {e:?}"));
        let second = wordcraft_docx::read(&saved).unwrap_or_else(|e| panic!("{name}: the saved file does not read back: {e:?}"));

        let (a, b) = (summarize(&first), summarize(&second));
        eprintln!("{name}: {} paragraphs, {} tables, {} media, {} sections", a.texts.len(), a.tables.len(), a.media.len(), a.sections);
        assert_eq!(a.texts, b.texts, "{name}: text changed across a save");
        assert_eq!(a.tables, b.tables, "{name}: table shape changed across a save");
        assert_eq!(a.media, b.media, "{name}: a media part changed across a save");
        assert_eq!(a.sections, b.sections, "{name}: section count changed across a save");
    }
}

/// Saving what was just saved changes nothing: the model is a fixed point after one save.
#[test]
fn a_second_save_is_a_fixed_point() {
    for name in ["corpus/small-valid.docx", "rtl/rtl-report.docx", "rtl/rtl-table-numbers.docx"] {
        let first = wordcraft_docx::read(&fixture(name)).unwrap_or_else(|e| panic!("{name}: read: {e:?}"));
        let once = wordcraft_docx::read(&wordcraft_docx::write(&first).unwrap()).unwrap();
        let twice = wordcraft_docx::read(&wordcraft_docx::write(&once).unwrap()).unwrap();
        assert_eq!(once, twice, "{name}: the second save changed the document");
    }
}
