//! A saved .docx names Tsuki Docs as its application in `docProps/app.xml`, not the upstream
//! name craft-docx writes by default.

use wordcraft_doc::{Document, Paragraph, para_block};

#[test]
fn saved_docx_names_tsuki_docs_as_its_application() {
    let mut doc = Document::new();
    doc.body = vec![para_block(Paragraph::new())];
    let bytes = wordcraft_docx::write(&doc).unwrap();
    let mut zip = craft_zip::Archive::open(&bytes, craft_zip::Limits { max_entries: 10_000, max_total_bytes: 64 << 20 }).unwrap();
    let app = String::from_utf8(zip.read("docProps/app.xml", 1 << 20).unwrap().unwrap()).unwrap();
    assert!(app.contains("<Application>Tsuki Docs</Application>"), "{app}");
    assert!(!app.contains("WordCraft"), "{app}");
}
