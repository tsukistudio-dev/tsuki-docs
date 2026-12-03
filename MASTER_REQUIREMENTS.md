# Tsuki Docs - Master Requirements

Merged project specification for Tsuki Docs, the Tsuki Studio word processor built on
WordCraft (https://github.com/storytold/wordcraft).

Sources (Mostafa, WhatsApp, 2026-12-03 ~02:43-02:44 EET):
- Message 1: wamid.HBgMMjAxNTUxMzY1MzE2FQIAEhggQUM4QTMyRTFGQjU2MjczRjg2MUMyQUI0QjBCMDg1QTIA
  (sections 1-64, cut at the WhatsApp length limit inside section 64)
- Message 2 (continuation): wamid.HBgMMjAxNTUxMzY1MzE2FQIAEhggQUM5NjVEOUExMTE2NDQyQzk3OTJGRjg1NzRFRkVBNjgA
  (sections 58-68, overlapping 58-64)

Integrity check (2026-12-03): all 68 numbered sections are present across the two messages.
Section numbering verified 1-68 with no gaps. Overlapping sections 58-64 are identical in
intent and merged without duplicating implementation.

---

## Message 1 (sections 1-64, as sent)

Project: Tsuki Docs — Professional Microsoft Word Alternative by Tsuki Studio

1. Project Objective

Build a complete, production-ready, high-performance native desktop word processor that provides the closest possible alternative to Microsoft Word 365 for Windows 11.

Use the existing open-source WordCraft project as the actual foundation of the application.

Do not rebuild the document editor, layout engine, rendering engine, or file-format architecture from scratch.

The objective is to create a substantially improved version of WordCraft that:

- Preserves all existing working functionality.
- Resolves confirmed user-reported bugs.
- Improves Microsoft Word compatibility.
- Provides reliable DOCX round-trip preservation.
- Improves typography and document pagination.
- Supports professional document editing.
- Provides excellent Arabic and multilingual support.
- Introduces advanced productivity features beyond Microsoft Word.
- Works completely offline without mandatory subscriptions.
- Integrates optionally with Tsuki Sheets and Tsuki Slides.

The application must be suitable for:

- Corporate documents.
- Business reports.
- Contracts.
- Legal documents.
- Academic research.
- Books.
- Training materials.
- Technical documentation.
- Policies and procedures.
- Letters and correspondence.
- Employee documentation.
- Financial reports.
- Long and complex documents.

The final product must be an actual professional desktop word processor, not a basic rich-text editor, web wrapper, prototype, or mockup.

2. Original Source Code

Use the official WordCraft repository:

https://github.com/storytold/wordcraft

Official releases:

https://github.com/storytold/wordcraft/releases

Official issue tracker:

https://github.com/storytold/wordcraft/issues

Official website:

https://www.getartcraft.com/apps/wordcraft

Known feature gaps:

https://github.com/storytold/wordcraft/blob/main/docs/gaps.md

Localization compatibility:

https://github.com/storytold/wordcraft/blob/main/docs/localization-parity.md

Version 0.19.1 was identified as the latest release on December 3, 2026.

Verify whether a newer suitable release is available when implementation begins.

Before making changes:

1. Clone or fork the official repository.
2. Read README.md.
3. Read AGENTS.md and contributor instructions.
4. Inspect architecture documentation.
5. Inspect the Rust workspace.
6. Inspect the document model.
7. Inspect the pagination and layout engine.
8. Inspect the text-rendering engine.
9. Inspect the DOCX import and export implementation.
10. Inspect shared craft-libs dependencies.
11. Inspect the existing formatting and editing commands.
12. Inspect localization and proofing modules.
13. Inspect CLI and MCP capabilities.
14. Inspect existing tests.
15. Inspect existing CI and release workflows.
16. Build the unmodified baseline where possible.
17. Record the exact upstream version and commit.

Preserve existing native Rust architecture.

Do not replace WordCraft with Electron, a browser-based contenteditable editor, an HTML editor, or an unrelated word-processing framework.

3. Product Identity and Licensing

Product name: Tsuki Docs

Developer: Tsuki Studio

Product family: Tsuki Office Suite

Create:

- Original application icon.
- Original application logo.
- Original installer branding.
- Original splash screen.
- Original About page.
- Original application identity.
- Original promotional materials.

WordCraft is distributed under MIT or Apache-2.0 licensing. Verify the applicable licenses in the repository and its dependencies.

Preserve all legally required:

- Copyright notices.
- License files.
- Third-party notices.
- Contributor acknowledgments.
- Attribution requirements.
- NOTICE files.

Remove upstream trademarked branding where necessary for independent distribution.

Do not remove required legal attribution.

Do not copy proprietary Microsoft Word source code, logos, fonts, icons, templates, or restricted assets.

The product must have its own identity while providing familiar Microsoft Word workflows.

4. Mandatory User Feedback Research

Before implementing major changes, investigate actual user feedback.

Research:

- Open GitHub issues.
- Closed GitHub issues.
- Recent pull requests.
- GitHub discussions.
- Reddit reviews.
- Hacker News discussions.
- Independent compatibility tests.
- YouTube reviews and comments.
- ArtCraft community discussions.
- Upstream feature-gap documentation.

Initial research references:

https://github.com/storytold/wordcraft/issues/66

https://github.com/storytold/wordcraft/issues/56

https://github.com/storytold/wordcraft/issues/3694

https://github.com/storytold/wordcraft/blob/main/docs/gaps.md

https://github.com/storytold/wordcraft/blob/main/docs/localization-parity.md

https://www.reddit.com/r/software/comments/1x4vrf4/has_anyone_tried_wordcraft_is_it_a_viable/

https://www.reddit.com/r/ArtCraftAI/comments/1xg2t81/whats_your_opinion_on_wordcraft/

https://www.reddit.com/r/ArtCraftAI/comments/1xnrm6y/something_interesting_positive_i_noticed_about/

https://www.reddit.com/r/ArtCraftAI/comments/1xhoa9z/how_does_artcraft_compare_to_other_open_source/

https://www.reddit.com/r/ArtCraftAI/comments/1y5d3m6/i_got_troubles_with_ai_doing_my_layout/

Investigate reported problems involving:

- DOCX compatibility.
- Document corruption.
- Pagination differences.
- Incorrect text wrapping.
- Font substitution.
- Object positioning.
- Floating images.
- Shape movement.
- WordArt.
- Tables.
- Image clipboard behavior.
- Google Docs compatibility.
- WebP interoperability.
- Charts and SmartArt preservation.
- Multilingual spellchecking.
- Arabic text rendering.
- RTL layout.
- Native printing.
- Document stability.
- MCP filesystem permissions.

Create USER_FEEDBACK.md.

For each issue, record:

- Original source.
- Date reported.
- Reported application version.
- Issue number where applicable.
- Severity.
- Reproduction steps.
- Expected Microsoft Word behavior.
- Actual WordCraft behavior.
- Current upstream status.
- Whether the issue remains reproducible.
- Proposed solution.
- Regression test.
- Actual implementation result.

Do not assume that historical bugs remain present in the latest version.

If a problem has already been resolved upstream, preserve the existing fix and add regression coverage where appropriate.

Prioritize reproducible user problems over speculative feature requests.

5. Development Priorities

P0 — Critical

- Document corruption.
- Data loss.
- Invalid DOCX files.
- Lost text.
- Lost images.
- Lost tables.
- Lost comments.
- Lost tracked changes.
- Incorrect document structure.
- Save failures.
- Application crashes.
- Security vulnerabilities.
- Unrestricted automation access.
- Incorrect pagination causing missing content.

P1 — High

- Microsoft Word compatibility.
- Page layout accuracy.
- Typography.
- Arabic and RTL support.
- Table editing.
- Image positioning.
- Styles.
- Headers and footers.
- Footnotes and endnotes.
- Track Changes.
- Comments.
- Clipboard compatibility.
- Printing.
- PDF export.
- Multilingual proofing.

P2 — Medium

- Advanced document design.
- Mail merge enhancements.
- Academic writing tools.
- Additional file formats.
- Automation.
- Document comparison.
- Template management.

P3 — Enhancements

- Optional AI.
- Collaboration.
- Cloud synchronization.
- Additional productivity integrations.

Never prioritize cosmetic redesign over document integrity and editing correctness.

6. Microsoft Word File Compatibility

Implement highly reliable support for Word documents.

Support:

- DOCX.
- DOC.
- DOCM.
- DOTX.
- DOTM.
- ODT.
- RTF.
- HTML.
- Markdown.
- TXT.
- LaTeX.
- PDF export.

Investigate additional formats where practical.

Where safe editing or exporting is unavailable, provide clearly identified read-only import.

Preserve:

- Paragraphs.
- Text runs.
- Character formatting.
- Paragraph formatting.
- Document styles.
- Character styles.
- Table styles.
- List styles.
- Theme fonts.
- Theme colors.
- Sections.
- Page settings.
- Margins.
- Page orientation.
- Columns.
- Headers.
- Footers.
- Page numbers.
- Footnotes.
- Endnotes.
- Images.
- Screenshots.
- Shapes.
- WordArt.
- Charts.
- SmartArt.
- Tables.
- Equations.
- Hyperlinks.
- Bookmarks.
- Cross-references.
- Fields.
- Content controls.
- Form fields.
- Comments.
- Comment threads.
- Tracked changes.
- Watermarks.
- Page borders.
- Text boxes.
- Embedded spreadsheets.
- OLE objects.
- Embedded fonts where legally supported.
- Custom XML.
- Document properties.
- Document protection settings.
- VBA project data.
- Unsupported OOXML parts and relationships where safe.

Do not silently remove unsupported document components.

Implement lossless pass-through for unsupported OOXML parts wherever possible.

Editing a single paragraph must not remove unrelated charts, pictures, comments, formatting, references, or embedded objects.

Do not flatten documents into images merely to preserve their appearance.

Editable content must remain editable wherever supported.

7. Safe Save and Document Integrity

Implement a reliable safe-save architecture.

Requirements:

- Atomic file replacement.
- Temporary file validation.
- ZIP package integrity checks.
- OOXML relationship validation.
- Required document-part validation.
- Backup before overwriting existing files.
- Recovery from interrupted saves.
- File locking.
- Save conflict detection.
- Read-only mode.
- Clear format-conversion warnings.

Before replacing an existing document:

1. Save changes to a temporary file.
2. Validate the generated package.
3. Verify expected document sections.
4. Verify text and object preservation.
5. Verify images and relationships.
6. Verify tracked changes and comments.
7. Verify unsupported preserved content.
8. Replace the original only after successful validation.

If validation fails, retain the original file.

Provide an optional Compatibility Report before saving complex documents.

Do not silently save a corrupted or structurally incomplete document.

8. Pagination and Layout Engine — Critical Requirement

Improve the existing WordCraft document layout engine.

Microsoft Word must be the primary compatibility reference.

Implement accurate:

- Line breaking.
- Word wrapping.
- Paragraph spacing.
- Character measurements.
- Font metrics.
- Page breaks.
- Section breaks.
- Column breaks.
- Table pagination.
- Footnote pagination.
- Header positioning.
- Footer positioning.
- Floating object placement.
- Widow and orphan control.
- Keep with next.
- Keep lines together.
- Page break before.
- Hyphenation.
- Text justification.
- Tab stops.

Support document sections with independently configured:

- Page size.
- Orientation.
- Margins.
- Columns.
- Headers.
- Footers.
- Page numbering.
- Vertical alignment.

Handle both:

- Manual page breaks.
- Automatic pagination.

Investigate Microsoft Word compatibility settings that affect layout.

Build a page-by-page comparison harness using actual Word-rendered reference documents where legitimate access exists.

Compare:

- Page count.
- Line count.
- Line breaks.
- Paragraph positions.
- Object positions.
- Table positions.
- Header positions.
- Footer positions.
- Footnote positions.
- Text measurements.

Do not force approximate pagination by inserting unnecessary manual page breaks.

Do not silently alter font sizes or document margins to make a document fit.

Clearly report when missing fonts or unsupported layout options prevent accurate rendering.

9. Complete Microsoft Word-Style Interface

Use Microsoft Word 365 for Windows 11 as the primary visual and workflow reference.

Study official Microsoft documentation and publicly available screenshots.

Preserve familiar interface structure:

- Title bar.
- Quick Access Toolbar.
- File menu.
- Backstage view.
- Ribbon.
- Horizontal ruler.
- Vertical ruler.
- Document page canvas.
- Navigation pane.
- Styles pane.
- Reviewing pane.
- Selection pane.
- Formatting pane.
- Status bar.
- Page count.
- Word count.
- Language indicator.
- Zoom slider.
- View controls.

Provide:

- Light theme.
- Dark theme.
- System theme.
- High contrast theme.
- Dark document canvas option.
- Classic ribbon.
- Simplified ribbon.
- Collapsible ribbon.
- Customizable Quick Access Toolbar.
- Adjustable side panels.

Do not redesign the application into an unrelated modern card-based interface.

Preserve familiar Word proportions, spacing, menu locations, and keyboard workflows.

Use independently designed icons and visual assets.

10. Complete Functional Ribbon

Implement or improve all major Word ribbon tabs.

Home

- Paste.
- Cut.
- Copy.
- Format Painter.
- Font family.
- Font size.
- Bold.
- Italic.
- Underline.
- Strikethrough.
- Superscript.
- Subscript.
- Text effects.
- Highlight color.
- Font color.
- Clear formatting.
- Bullets.
- Numbering.
- Multilevel lists.
- Indentation.
- Alignment.
- Line spacing.
- Paragraph spacing.
- Borders.
- Shading.
- Styles.
- Find.
- Replace.
- Select.

Insert

- Cover page.
- Blank page.
- Page break.
- Tables.
- Pictures.
- Screenshots.
- Shapes.
- Icons.
- SmartArt.
- Charts.
- Text boxes.
- WordArt.
- Links.
- Bookmarks.
- Cross-references.
- Comments.
- Header.
- Footer.
- Page number.
- Date and time.
- Signature line.
- Equations.
- Symbols.
- Embedded objects.

Design

- Document themes.
- Theme colors.
- Theme fonts.
- Style sets.
- Paragraph spacing.
- Theme effects.
- Watermark.
- Page color.
- Page borders.

Layout

- Margins.
- Orientation.
- Size.
- Columns.
- Breaks.
- Line numbers.
- Hyphenation.
- Indentation.
- Paragraph spacing.
- Object positioning.
- Wrap Text.
- Bring Forward.
- Send Backward.
- Selection Pane.
- Align.
- Group.
- Rotate.

References

- Table of Contents.
- Footnotes.
- Endnotes.
- Citations.
- Source management.
- Bibliography.
- Captions.
- Table of Figures.
- Cross-references.
- Index.
- Table of Authorities where supported.

Mailings

- Envelopes.
- Labels.
- Mail Merge.
- Select Recipients.
- Edit Recipient List.
- Insert Merge Field.
- Rules.
- Preview Results.
- Finish and Merge.

Review

- Spelling.
- Grammar.
- Thesaurus.
- Word Count.
- Read Aloud.
- Translate where configured.
- Language.
- Comments.
- Track Changes.
- Accept.
- Reject.
- Compare.
- Combine.
- Restrict Editing.
- Accessibility Checker.

View

- Print Layout.
- Read Mode.
- Web Layout.
- Outline.
- Draft.
- Navigation Pane.
- Ruler.
- Gridlines.
- Zoom.
- One Page.
- Multiple Pages.
- Page Width.
- New Window.
- Arrange All.
- Split.
- View Side by Side.
- Switch Windows.

Developer

- Macros.
- Automation.
- Content controls.
- Form fields.
- Add-ins.
- Document templates.

Every visible command must perform a real operation.

Unsupported commands must be disabled with an explanation or excluded from the release interface.

11. Professional Text Editing

Implement robust text-editing behavior.

Support:

- Text insertion.
- Text deletion.
- Paragraph creation.
- Multi-paragraph selection.
- Word selection.
- Sentence selection.
- Multiple selection where practical.
- Keyboard navigation.
- Mouse selection.
- Drag-and-drop text.
- Undo.
- Redo.
- Repeat last action.
- Clipboard operations.
- Find and Replace.
- AutoCorrect.
- AutoText.
- AutoComplete.
- Quick Parts.
- Special characters.
- Unicode input.
- IME input.

Implement context-aware editing behavior.

Ensure that deleting a paragraph, changing a section, or moving an object does not corrupt surrounding document structure.

Undo and redo must support:

- Text edits.
- Formatting.
- Tables.
- Images.
- Shapes.
- Styles.
- Sections.
- Page settings.
- Headers.
- Footers.
- Comments.
- Supported tracked changes.

Use appropriate editing transactions for complex operations.

12. Advanced Font System

Provide a professional Microsoft Word-style typography system.

Allow users to select fonts installed on their computer.

Examples:

- Aptos.
- Calibri.
- Calibri Light.
- Segoe UI.
- Arial.
- Arial Narrow.
- Cambria.
- Times New Roman.
- Georgia.
- Tahoma.
- Verdana.
- Custom installed fonts.

Implement:

- System font enumeration.
- Font search.
- Font previews.
- Recent fonts.
- Favorite fonts.
- Font family selection.
- Font face selection.
- Variable font support where practical.
- Font fallback.
- Missing-font detection.
- Theme font support.

Support all available font faces, including:

- Thin.
- Light.
- Regular.
- Medium.
- Semibold.
- Bold.
- Extra Bold.
- Black.
- Condensed.
- Extended.
- Italic.

Font sizes must be displayed in points.

Support fractional point sizes and custom numeric values.

Implement:

- Bold.
- Italic.
- Underline styles.
- Double underline.
- Strikethrough.
- Double strikethrough.
- Superscript.
- Subscript.
- Small caps.
- All caps.
- Hidden text.
- Character scaling.
- Character spacing.
- Kerning.
- Position adjustment.
- Font color.
- Highlighting.
- Text effects.

Preserve the exact underlying font settings of imported Word documents.

Do not silently substitute fonts when saving an unrelated modification.

Do not distribute proprietary font files without authorization.

Provide a missing-font report and allow user-approved font substitution.

13. Arabic and RTL Support — Critical Requirement

Arabic must be a first-class supported language.

Review the existing upstream Arabic implementation before making changes.

Investigate:

https://github.com/storytold/wordcraft/issues/66

https://github.com/storytold/wordcraft/issues/56

Preserve existing fixes and improve remaining gaps.

Implement and verify:

- Correct Arabic letter shaping.
- Proper character joining.
- Unicode bidirectional processing.
- Mixed Arabic and English paragraphs.
- Arabic punctuation.
- Arabic diacritics.
- Arabic and Western numerals.
- Arabic paragraph direction.
- Arabic text alignment.
- Arabic numbering.
- Arabic bullet lists.
- Right-to-left tables.
- Right-to-left columns.
- Right-to-left sections.
- Arabic headers and footers.
- Arabic footnotes.
- Arabic endnotes.
- Arabic captions.
- Arabic equations where supported.
- Arabic comments.
- Arabic tracked changes.
- Arabic search and replace.
- Arabic spellchecking.
- Arabic PDF export.
- Arabic printing.
- Arabic document navigation.
- Complete Arabic interface localization.

Support Arabic numbering schemes, including appropriate alphabetical and Abjad numbering.

Implement configurable digit display and direction without modifying the underlying document text unnecessarily.

Use proper Unicode shaping and bidirectional algorithms.

Do not manually reverse Arabic strings.

Test:

- Arabic-only documents.
- English-only documents.
- Mixed Arabic-English documents.
- Arabic tables.
- Arabic legal contracts.
- Arabic academic documents.
- Arabic forms.
- Arabic headers and footers.
- Arabic PDF output.

Verify consistency across editing, print preview, PDF export, and DOCX files reopened in Word.

14. Paragraph Formatting

Implement complete paragraph formatting.

Support:

- Align Left.
- Center.
- Align Right.
- Justify.
- Distributed alignment where supported.
- Left indentation.
- Right indentation.
- First-line indentation.
- Hanging indentation.
- Paragraph spacing before.
- Paragraph spacing after.
- Single line spacing.
- 1.15 line spacing.
- 1.5 line spacing.
- Double spacing.
- Exact spacing.
- At least spacing.
- Multiple line spacing.
- Tab stops.
- Left tabs.
- Center tabs.
- Right tabs.
- Decimal tabs.
- Bar tabs.
- Tab leaders.
- Paragraph borders.
- Paragraph shading.
- Outline levels.
- Widow and orphan control.
- Keep with next.
- Keep lines together.
- Page break before.

Provide a complete Paragraph dialog with live preview.

Preserve imported paragraph properties accurately.

15. Styles and Formatting System

Implement a complete Word-compatible style architecture.

Support:

- Paragraph styles.
- Character styles.
- Linked styles.
- Table styles.
- List styles.
- Default paragraph style.
- Normal style.
- Heading styles.
- Title.
- Subtitle.
- Caption.
- Quote.
- Emphasis.
- Strong.
- Footnote styles.
- Custom styles.

Implement:

- Create style.
- Modify style.
- Rename style.
- Delete style.
- Duplicate style.
- Style inheritance.
- Based-on styles.
- Following paragraph styles.
- Style sets.
- Style gallery.
- Style inspector.
- Reveal Formatting.
- Manage Styles.
- Select all matching styles.
- Clear direct formatting.
- Update style from selection.
- Import styles.
- Export styles.

Preserve formatting inherited from themes and document defaults.

Do not unnecessarily convert inherited formatting into direct formatting.

Ensure changes to a style correctly propagate throughout the document.

Support optional updating of associated table-of-contents entries.

16. Bullets, Numbering, and Multilevel Lists

Implement accurate Word-compatible list behavior.

Support:

- Bulleted lists.
- Numbered lists.
- Multilevel lists.
- Custom bullet symbols.
- Picture bullets where supported.
- Custom number formats.
- Roman numerals.
- Alphabetical numbering.
- Arabic numbering.
- Outline numbering.
- Legal numbering.
- Restart numbering.
- Continue numbering.
- Set numbering value.
- Increase level.
- Decrease level.
- Define new list style.
- Link list levels to heading styles.

Preserve DOCX numbering definitions and relationships.

Test complex numbered contracts containing clauses such as:

1. 

1.1.
1.1.1.
(a).
(i).

Ensure editing one list does not unintentionally restart or renumber unrelated lists.

17. Page Layout and Document Sections

Implement a complete page-layout system.

Support standard page sizes:

- A3.
- A4.
- A5.
- Letter.
- Legal.
- Executive.
- Custom sizes.

Support:

- Portrait.
- Landscape.
- Custom margins.
- Mirrored margins.
- Gutter margins.
- Book fold where practical.
- Multiple columns.
- Column spacing.
- Column separators.
- Page borders.
- Page background colors.
- Watermarks.
- Page alignment.
- Vertical alignment.
- Line numbering.
- Hyphenation.

Implement:

- Next Page section breaks.
- Continuous section breaks.
- Even Page section breaks.
- Odd Page section breaks.
- Manual page breaks.
- Column breaks.

Allow different page layouts within a single document.

Preserve imported section properties accurately.

18. Headers, Footers, and Page Numbering

Implement professional header and footer editing.

Support:

- First-page header.
- First-page footer.
- Different odd and even pages.
- Different headers by section.
- Different footers by section.
- Link to Previous.
- Unlink from Previous.
- Header distance.
- Footer distance.
- Images.
- Tables.
- Shapes.
- Fields.
- Document properties.
- Page numbers.

Page numbering must support:

- Current page.
- Total pages.
- Section page numbering.
- Restart at custom number.
- Continue from previous section.
- Arabic numerals.
- Roman numerals.
- Alphabetical numbering.
- Chapter-based numbering where supported.

Support professional formats such as Page 1 of 10.

Ensure page-number fields update when document pagination changes.

Do not convert dynamic fields into static text unnecessarily.

19. Professional Tables — High Priority

Improve the existing table engine.

Support:

- Insert table.
- Draw table.
- Convert text to table.
- Convert table to text.
- Add rows.
- Add columns.
- Delete rows.
- Delete columns.
- Merge cells.
- Split cells.
- Split table.
- Nested tables.
- Repeat header rows.
- Distribute rows.
- Distribute columns.
- AutoFit to contents.
- AutoFit to window.
- Fixed column widths.
- Preferred table width.
- Exact row heights.
- Minimum row heights.
- Table alignment.
- Cell alignment.
- Cell margins.
- Cell spacing.
- Text direction.
- Table positioning.
- Text wrapping around tables.

Implement:

- Table styles.
- Header-row styling.
- Total-row styling.
- Banded rows.
- Banded columns.
- First-column formatting.
- Last-column formatting.
- Borders.
- Shading.
- Cell background colors.
- Custom border widths.
- Diagonal borders.
- Table formulas.
- Sorting.
- Table captions.

Correctly handle tables that span multiple pages.

Support:

- Allow row to break across pages.
- Prevent row breaking.
- Repeat table headers.
- Keep captions with tables.
- Preserve merged-cell behavior across pages.

Investigate reported table-design and layout problems.

Maintain editable tables throughout DOCX round trips.

Never convert an editable table into an image merely because the layout engine cannot handle it.

20. Images and Screenshots

Improve image handling and positioning.

Support:

- PNG.
- JPEG.
- WebP.
- SVG.
- GIF.
- BMP.
- TIFF.
- EMF.
- WMF.
- Other supported image formats.

Implement:

- Insert image.
- Paste image.
- Drag-and-drop image.
- Screenshot insertion.
- Replace picture.
- Crop.
- Crop to Shape.
- Resize.
- Rotate.
- Flip.
- Aspect-ratio lock.
- Transparency.
- Brightness.
- Contrast.
- Saturation.
- Recolor.
- Picture borders.
- Picture shadows.
- Compress Pictures.
- Reset Picture.
- Alternative text.

Preserve original image data unless the user explicitly requests destructive editing or compression.

Investigate WebP interoperability with Microsoft Word, Google Docs, and other document editors.

Where an image format is not reliably interoperable, preserve the original image and provide a compatible fallback representation where permitted by the document format.

Never silently remove images during format conversion.

Preserve screenshots embedded in corporate documents.

21. Floating Objects and Text Wrapping

This is a major usability requirement based on user feedback.

Implement accurate Word-style positioning for:

- Images.
- Shapes.
- Text boxes.
- WordArt.
- Charts.
- SmartArt.
- Embedded objects.

Support wrapping modes:

- In Line with Text.
- Square.
- Tight.
- Through.
- Top and Bottom.
- Behind Text.
- In Front of Text.

Support:

- Move with text.
- Fix position on page.
- Lock anchor.
- Allow overlap.
- Position relative to page.
- Position relative to margins.
- Position relative to paragraph.
- Position relative to column.
- Position relative to character.
- Horizontal offset.
- Vertical offset.
- Distance from surrounding text.

Allow users to move and resize objects freely where the selected positioning mode permits.

Ensure that object movement updates document anchors correctly.

Implement visual anchor indicators and layout-option controls.

Prevent unintended object movement when editing nearby paragraphs.

Preserve positioning and wrapping through DOCX import and export.

22. Shapes, Text Boxes, and WordArt

Implement comprehensive shape editing.

Support:

- Rectangles.
- Rounded rectangles.
- Circles.
- Ellipses.
- Arrows.
- Lines.
- Connectors.
- Flowchart shapes.
- Callouts.
- Stars.
- Banners.
- Freeform shapes.

Implement:

- Solid fills.
- Gradient fills.
- Picture fills.
- Pattern fills.
- Shape transparency.
- Outline colors.
- Outline widths.
- Dashed outlines.
- Shadows.
- Reflections.
- Glow.
- Rotation.
- Grouping.
- Ungrouping.
- Alignment.
- Distribution.
- Layer ordering.

Provide a functional Selection Pane.

Improve WordArt with:

- Editable text.
- Text fills.
- Text outlines.
- Text shadows.
- Text transformations.
- Rotation.
- Resizing.
- Text wrapping.

Preserve unsupported shape and WordArt metadata during document saves.

23. Charts and Embedded Spreadsheet Data

Implement professional editable charts.

Support:

- Column charts.
- Bar charts.
- Line charts.
- Area charts.
- Pie charts.
- Doughnut charts.
- Scatter charts.
- Combination charts.
- Other chart types where supported.

Allow users to configure:

- Data source.
- Categories.
- Series.
- Chart title.
- Axis titles.
- Legend.
- Data labels.
- Gridlines.
- Colors.
- Number formats.
- Axis limits.
- Secondary axes where supported.

Provide an editable spreadsheet-like chart data editor.

Preserve embedded Excel workbooks and chart XML.

Do not replace editable charts with screenshots.

Integrate optionally with Tsuki Sheets.

The application must remain independently usable without Tsuki Sheets.

24. SmartArt and Diagram Builder

Improve SmartArt preservation and editing.

Support common diagrams:

- Lists.
- Processes.
- Cycles.
- Hierarchies.
- Relationships.
- Matrices.
- Pyramids.
- Organization charts.
- Flowcharts.
- Timelines.

Provide:

- Add shape.
- Delete shape.
- Reorder.
- Promote.
- Demote.
- Automatic layout.
- Edit text.
- Change colors.
- Change styles.

Preserve original imported SmartArt data.

Where full editing is unavailable, preserve the original diagram and clearly identify unsupported operations.

Do not silently discard diagrams during save operations.

25. Equations and Mathematical Editing

Implement a professional equation editor.

Support:

- Fractions.
- Superscripts.
- Subscripts.
- Radicals.
- Integrals.
- Summations.
- Products.
- Limits.
- Matrices.
- Determinants.
- Greek symbols.
- Mathematical operators.
- Functions.
- Brackets.
- Piecewise functions.

Support:

- Office Math Markup Language.
- LaTeX input where practical.
- UnicodeMath-compatible input where feasible.
- Linear equation editing.
- Professional equation display.

Preserve imported equations as editable mathematical objects wherever supported.

Ensure equations render correctly in DOCX, PDF, and print output.

Do not convert equations into low-resolution images unnecessarily.

26. References and Academic Writing

Implement comprehensive academic and technical writing functionality.

Table of Contents

Support:

- Automatic TOC.
- Custom TOC.
- Heading-level selection.
- Page numbers.
- Hyperlinks.
- Tab leaders.
- Custom formatting.
- Update page numbers.
- Update entire table.

Footnotes and Endnotes

Support:

- Insert footnote.
- Insert endnote.
- Convert footnotes to endnotes.
- Custom numbering.
- Restart numbering.
- Continuous numbering.
- Section-based numbering.
- Custom separators.

Citations

Provide a local source manager.

Support:

- Books.
- Journal articles.
- Websites.
- Conference papers.
- Reports.
- Theses.
- Government publications.
- Other common source types.

Support citation styles such as:

- APA.
- MLA.
- Chicago.
- Harvard.
- IEEE.
- Vancouver.

Evaluate Citation Style Language and legally compatible processing libraries.

Implement:

- Insert citation.
- Edit citation.
- Manage sources.
- Generate bibliography.
- Update bibliography.
- Import BibTeX.
- Import RIS.
- Export source libraries.

Do not fabricate publication details, authors, references, or DOI values.

Captions and Cross-References

Support:

- Figure captions.
- Table captions.
- Equation captions.
- Custom labels.
- Automatic numbering.
- Chapter numbering.
- Cross-references.
- Table of Figures.
- Table of Tables.
- Index entries.
- Index generation.

Keep fields and references synchronized when document structure changes.

27. Fields, Bookmarks, and Dynamic Content

Implement common Word field functionality.

Support relevant field types, including:

- PAGE.
- NUMPAGES.
- SECTION.
- SECTIONPAGES.
- DATE.
- TIME.
- AUTHOR.
- TITLE.
- FILENAME.
- DOCPROPERTY.
- REF.
- PAGEREF.
- SEQ.
- TOC.
- MERGEFIELD.
- IF.
- ASK and FILLIN where safe and practical.

Implement:

- Insert field.
- Edit field.
- Update field.
- Update all fields.
- Toggle field codes.
- Lock field.
- Unlock field.
- Preserve unsupported field instructions.

Support bookmarks:

- Create.
- Rename.
- Delete.
- Navigate.
- Link.
- Cross-reference.

Do not automatically execute unsafe external field operations.

Preserve original field instructions where evaluation is unsupported.

28. Content Controls and Forms

Implement professional document forms.

Support:

- Plain-text content controls.
- Rich-text content controls.
- Checkboxes.
- Dropdown lists.
- Combo boxes.
- Date pickers.
- Picture controls.
- Repeating sections where practical.
- Legacy form fields where supported.

Allow users to configure:

- Placeholder text.
- Default values.
- Validation.
- Titles.
- Tags.
- Allowed values.
- Required fields.
- Editing restrictions.

Provide form-design and form-filling modes.

Preserve existing Word content controls.

Do not silently discard structured document tags or associated custom XML.

29. Track Changes

Implement reliable professional revision tracking.

Support:

- Insertions.
- Deletions.
- Text replacements.
- Formatting changes.
- Paragraph changes.
- Table changes.
- Style changes.
- Object changes where supported.
- Move tracking where supported.

Implement:

- Enable Track Changes.
- Disable Track Changes.
- Track changes for everyone.
- Author identification.
- Revision timestamps.
- Revision colors.
- Simple Markup.
- All Markup.
- No Markup.
- Original view.
- Reviewing Pane.
- Previous Change.
- Next Change.
- Accept Change.
- Reject Change.
- Accept All.
- Reject All.
- Filter changes by author.

Preserve imported revision metadata.

Never automatically accept or reject existing tracked changes when opening or saving a document.

Test documents containing hundreds of revisions and multiple reviewers.

30. Comments and Document Review

Implement:

- Add comment.
- Reply.
- Edit comment.
- Delete comment.
- Resolve.
- Reopen.
- Comment threads.
- Comment anchors.
- Comment author.
- Comment timestamps.
- Comment balloons.
- Reviewing pane.
- Navigate comments.
- Filter comments.
- Export comments.

Preserve modern and legacy Word comment structures where practical.

Do not remove comments during unrelated document edits.

Provide optional local review workflows without requiring cloud collaboration.

31. Multilingual Spelling and Grammar

Improve WordCraft's proofing system.

Research actual user feedback concerning multilingual proofing.

Support document-level, paragraph-level, and text-run-level language selection.

Allow multiple proofing languages within one document.

Support downloadable language packs.

Prioritize:

- English.
- Arabic.
- French.
- German.
- Spanish.
- Italian.
- Portuguese.
- Turkish.
- Other upstream-supported languages.

Implement:

- Spellchecking.
- Grammar checking where supported.
- Punctuation checking.
- Repeated word detection.
- AutoCorrect.
- Custom dictionaries.
- Ignore word.
- Ignore all.
- Add to dictionary.
- Language detection.
- Hyphenation dictionaries.
- Thesaurus.
- Writing suggestions.

Use established, legally compatible tools and dictionaries.

Evaluate local LanguageTool-compatible functionality, Hunspell, and existing WordCraft proofing modules.

Do not require external AI services for basic spellchecking.

Allow optional advanced grammar checking through user-configured services.

Clearly distinguish actual grammar checking from simple spelling suggestions.

Do not transmit confidential document text without explicit authorization.

32. Mail Merge

Implement or improve complete Word-style mail merge.

Support data sources:

- XLSX.
- CSV.
- TSV.
- JSON.
- ODS.
- Local databases where practical.
- Tsuki Sheets.

Support document types:

- Letters.
- Contracts.
- Certificates.
- Envelopes.
- Labels.
- Employee documents.
- Personalized reports.

Implement:

- Select recipients.
- Edit recipient list.
- Filter recipients.
- Sort recipients.
- Insert merge fields.
- Preview results.
- Find recipient.
- Conditional fields.
- Greeting lines.
- Address blocks.
- Format merged values.
- Merge selected records.
- Merge all records.
- Generate individual documents.
- Generate one combined document.
- Export merged PDFs.

Support images and tables populated from data where practical.

Never invent missing data.

Provide validation before generating documents.

Do not automatically send merged emails without explicit user authorization.

33. Clipboard and Copy/Paste Compatibility

Implement reliable cross-application clipboard behavior.

Support copying and pasting from:

- Microsoft Word.
- Microsoft Excel.
- Microsoft PowerPoint.
- Google Docs.
- Google Sheets.
- Google Slides.
- LibreOffice.
- Web browsers.
- PDF viewers.
- Text editors.
- Image editors.

Support:

- Plain text.
- Rich text.
- HTML.
- RTF.
- Images.
- SVG.
- Editable tables.
- Supported native document clipboard formats.

Provide Paste Special options:

- Keep source formatting.
- Merge formatting.
- Keep text only.
- Use destination styles.
- Paste as picture.
- Paste as editable table.
- Paste Link where supported.

Preserve:

- Fonts.
- Point sizes.
- Colors.
- Paragraph spacing.
- Hyperlinks.
- Table structures.
- Borders.
- Images.
- List numbering.

Sanitize pasted HTML and SVG.

Test large clipboard payloads and complex tables copied from Excel.

Do not silently discard richer supported clipboard representations.

34. Navigation and Document Views

Implement professional document navigation.

Support:

- Print Layout.
- Draft View.
- Web Layout.
- Read Mode.
- Outline View.
- One Page.
- Multiple Pages.
- Page Width.
- Side-to-side page movement where practical.
- Vertical page movement.
- Split View.

Navigation Pane must include:

- Headings.
- Pages.
- Search results.

Allow users to:

- Navigate headings.
- Reorder supported document sections through heading navigation.
- Jump to page.
- Jump to bookmark.
- Jump to comment.
- Jump to footnote.
- Jump to table.
- Jump to image.
- Jump to field.

Preserve document scroll position when switching views.

Provide a distraction-free writing mode and optional focus mode.

35. Search and Replace

Implement advanced Find and Replace.

Support:

- Find Next.
- Find Previous.
- Replace.
- Replace All.
- Case sensitivity.
- Whole words.
- Wildcards.
- Regular expressions where practical.
- Unicode-aware searching.
- Arabic text searching.

Support searching by:

- Font family.
- Font size.
- Font color.
- Style.
- Paragraph formatting.
- Highlighting.
- Special characters.
- Paragraph breaks.
- Page breaks.
- Section breaks.

Provide preview before applying extensive document-wide replacements.

Implement document-wide font and style replacement.

Do not change unrelated formatting.

36. PDF Export and Native Printing

Provide accurate professional PDF export.

Requirements:

- Selectable text.
- Vector graphics where practical.
- Correct page dimensions.
- Correct page count.
- Accurate fonts.
- Font embedding where licensed.
- Correct line breaks.
- Correct image positioning.
- Correct table formatting.
- Arabic shaping.
- Hyperlinks.
- Bookmarks.
- Document outlines.
- Accessibility metadata where supported.

Support:

- Standard PDF.
- PDF/A where validated.
- PDF page-range export.
- Selected-content export.
- Export with comments.
- Export without comments.
- Export with tracked-change markup where supported.

Implement native printing through supported operating-system facilities.

Include:

- Print preview.
- Printer selection.
- Paper size.
- Orientation.
- Margins.
- Page range.
- Copies.
- Collation.
- Duplex printing where supported.
- Multiple pages per sheet.
- Color.
- Grayscale.
- Print markup.
- Print selected content.

Use the same layout model for editing, PDF export, and printing wherever practical.

Do not silently produce different pagination in print output.

37. Additional Import and Export Formats

Support reliable import and export of:

- DOCX.
- ODT.
- RTF.
- HTML.
- Markdown.
- TXT.
- LaTeX.
- PDF.
- EPUB where feasible.

For each format, clearly identify:

- Supported editing features.
- Preserved features.
- Unsupported features.
- Potential conversion losses.

Improve OpenDocument Format compatibility.

Preserve existing Markdown source editing.

Provide a split Markdown mode:

- Editable source.
- Live rendered preview.
- Synchronized navigation.

Allow importing PDF content as an optional advanced feature.

Clearly distinguish reconstructed editable PDF content from exact document conversion.

Preserve document accessibility where possible.

Do not claim lossless conversion between fundamentally different file formats.

38. Document Templates and Quick Parts

Create a professional library of original templates.

Include:

- Business reports.
- Corporate letters.
- Meeting minutes.
- Executive summaries.
- Policies.
- Procedures.
- Contracts.
- Project proposals.
- CVs.
- Cover letters.
- Academic papers.
- Research reports.
- Training manuals.
- Financial reports.
- Employee forms.
- Invoices.
- Certificates.
- Books.

Provide:

- Template search.
- Template categories.
- Template preview.
- Create from template.
- Save as template.
- Import template.
- Export template.
- Favorite templates.

Implement reusable content blocks:

- Quick Parts.
- AutoText.
- Standard clauses.
- Company disclaimers.
- Signature blocks.
- Tables.
- Cover pages.
- Headers.
- Footers.

Allow users to organize and reuse content across documents.

Do not include proprietary Microsoft templates without authorization.

39. Tsuki Designer — Intelligent Document Formatting

Create a local-first document-design assistant.

Product feature name: Tsuki Designer.

Analyze:

- Heading hierarchy.
- Paragraph spacing.
- Font consistency.
- Document margins.
- Table formatting.
- Image placement.
- Page breaks.
- Whitespace.
- Section structure.
- Numbered lists.
- Captions.
- Headers.
- Footers.

Generate professional formatting suggestions.

Use rule-based and constraint-based algorithms before introducing optional AI.

Provide multiple formatting alternatives for:

- Corporate reports.
- Academic reports.
- Legal documents.
- Business letters.
- Manuals.
- Books.
- Policies.
- Executive summaries.

Suggestions must preserve:

- Original text.
- Original numbers.
- Tables.
- Images.
- Screenshots.
- Citations.
- Comments.
- Tracked changes.
- Document structure.
- Existing links.

Do not rewrite content unless explicitly requested.

Provide:

- Before and after preview.
- Selective application.
- Apply to selection.
- Apply to section.
- Apply to entire document.
- Undo.
- Change reports.

40. One-Click Document Redesign

Implement a dedicated tool for improving existing Word documents.

Allow users to automatically:

- Standardize fonts.
- Standardize heading sizes.
- Improve paragraph spacing.
- Correct inconsistent indentation.
- Improve table design.
- Standardize table colors.
- Align images.
- Improve margins.
- Fix unnecessary blank pages.
- Improve page breaks.
- Apply professional styles.
- Apply corporate branding.
- Standardize headers and footers.

Provide protection options:

- Keep all original text.
- Keep all numerical data.
- Keep all screenshots.
- Keep all images.
- Keep all tables.
- Keep all references.
- Keep all comments.
- Keep all tracked changes.
- Keep existing section structure.
- Keep existing page breaks where requested.

The protected-content options must be genuinely enforced.

Provide preview and approval before applying changes.

Never alter document meaning or legal wording merely to improve appearance.

41. Document Health Check

Create an advanced document auditing system.

Detect:

- Missing fonts.
- Inconsistent fonts.
- Inconsistent font sizes.
- Broken hyperlinks.
- Broken cross-references.
- Missing images.
- Unsupported document objects.
- Unexpected blank pages.
- Text overflow.
- Objects outside page boundaries.
- Unintentionally overlapping objects.
- Inconsistent paragraph spacing.
- Inconsistent heading hierarchy.
- Inconsistent numbering.
- Inconsistent table widths.
- Incorrect page numbering.
- Unused styles.
- Hidden content.
- Unresolved comments.
- Unaccepted tracked changes.
- Missing accessibility descriptions.
- Excessive file size.
- Compatibility risks.

Classify issues by severity.

Allow users to:

- Navigate to the affected content.
- Preview recommended fixes.
- Apply individual fixes.
- Apply selected fixes.
- Export an audit report.

Do not automatically apply destructive changes.

42. Document Compare

Implement an advanced comparison system.

Allow users to compare two document versions.

Detect:

- Added text.
- Removed text.
- Replaced text.
- Moved paragraphs.
- Changed numbers.
- Changed formatting.
- Changed headings.
- Changed styles.
- Changed tables.
- Changed table cells.
- Changed images.
- Changed headers.
- Changed footers.
- Changed page settings.
- Changed comments.
- Changed references.
- Changed fields.

Provide:

- Side-by-side view.
- Synchronized scrolling.
- Highlighted changes.
- Change navigation.
- Summary of differences.
- Exportable comparison report.
- Optional combined document with tracked revisions.

Distinguish formatting differences from meaningful content changes.

Do not automatically merge conflicting document changes without user approval.

43. Advanced Contract Review

Implement a professional document-comparison workflow for contracts and policies.

Support:

- Clause detection.
- Numbered-clause navigation.
- Clause comparison.
- Changed dates.
- Changed financial amounts.
- Changed names.
- Changed obligations.
- Added clauses.
- Removed clauses.
- Missing signatures or fields.
- Unresolved placeholders.

Provide structural analysis and clear source references.

Do not present automated legal interpretation as guaranteed legal advice.

Optional AI-based interpretation must clearly distinguish extracted text, factual differences, and model-generated suggestions.

44. Corporate Brand Kits

Create a shared branding architecture compatible with Tsuki Slides and Tsuki Sheets where practical.

Allow users to define:

- Company name.
- Company logo.
- Primary colors.
- Secondary colors.
- Accent colors.
- Default fonts.
- Heading styles.
- Body styles.
- Table styles.
- Header styles.
- Footer styles.
- Cover pages.
- Approved templates.
- Standard disclaimers.

Allow users to apply a brand kit to existing documents.

Provide:

- Preview.
- Selective application.
- Document-wide application.
- Save brand kit.
- Import brand kit.
- Export brand kit.

Preserve document content and data.

45. Data-Driven Documents

Implement reusable documents linked to structured local data.

Support sources:

- XLSX.
- CSV.
- JSON.
- SQLite.
- Tsuki Sheets.

Allow users to link:

- Text fields.
- KPI values.
- Tables.
- Charts.
- Images.
- Names.
- Dates.
- Financial amounts.
- Reporting periods.

Provide:

- Source selection.
- Data-field mapping.
- Refresh.
- Refresh All.
- Source replacement.
- Connection management.
- Data validation.
- Refresh report.

Example workflow:

1. Create a monthly business report.
2. Link tables and metrics to a spreadsheet.
3. Replace the spreadsheet next month.
4. Refresh the document.
5. Preserve the layout.
6. Update only connected data.

Do not automatically rewrite conclusions or invent missing values.

Require authorization before refreshing external network data sources.

46. Batch Document Generator

Implement reusable document generation beyond traditional mail merge.

Allow templates to contain:

- Variables.
- Repeating sections.
- Conditional paragraphs.
- Dynamic tables.
- Image placeholders.
- Chart placeholders.
- Conditional page breaks.
- Optional sections.

Example applications:

- Employee contracts.
- Performance reports.
- Certificates.
- Business letters.
- Invoices.
- Training documents.
- Monthly reports.

Provide:

- Data import.
- Field mapping.
- Template validation.
- Document preview.
- Batch generation.
- File naming rules.
- Individual PDF export.
- Combined PDF export.
- Error reports.

The feature must work locally without mandatory AI.

47. Optional AI Assistant

Preserve existing WordCraft CLI and MCP capabilities after security review.

Provide optional AI functionality for:

- Writing assistance.
- Document summarization.
- Rewriting.
- Proofreading.
- Grammar improvement.
- Translation.
- Tone adjustment.
- Document outlines.
- Table generation.
- Report generation.
- Formatting suggestions.
- Citation organization.
- Extracting action items.
- Comparing documents.

Support:

- Local models where practical.
- Ollama-compatible endpoints.
- User-provided API keys.
- Authorized OpenAI-compatible endpoints.
- Additional configurable providers.

AI must remain completely optional.

The word processor must work without:

- Internet access.
- AI accounts.
- API keys.
- Paid subscriptions.

Require explicit approval before sending document content externally.

Allow users to choose exactly which content may be shared.

Provide a preview of proposed modifications.

Support undo for AI changes.

Never silently replace existing document content.

Never fabricate references, statistics, legal clauses, financial results, or business findings.

48. MCP and Automation Security — Critical Requirement

Investigate the security issue reported at:

https://github.com/storytold/wordcraft/issues/3694

Verify whether the selected upstream version still allows overly broad filesystem access through headless MCP sessions.

If present, treat it as a release-blocking security defect.

Implement secure-by-default automation.

Requirements:

- Explicit filesystem access boundaries.
- Read-only and read/write permissions.
- User-approved document access.
- User-approved workspace folders.
- Deny unrestricted filesystem access by default.
- Canonical path validation.
- Symlink traversal protection.
- Path traversal protection.
- Restricted output destinations.
- Secure handling of temporary files.
- Confirmation for destructive operations.
- Separate automation permissions from ordinary document editing.
- No implicit access to credentials or configuration files.
- No automatic execution of commands embedded in documents.

Treat imported document content as untrusted data.

Document text must not grant additional permissions or override automation security controls.

Implement tests confirming that unauthorized file reads and writes are denied.

Preserve useful automation functionality without allowing unrestricted access.

Document the automation security model.

49. VBA and Macro Compatibility

Implement compatibility in controlled stages.

Stage A: Preservation

- Preserve VBA projects in DOCM files.
- Preserve macro-enabled content types.
- Preserve macro relationships.
- Preserve macro-enabled templates.
- Preserve custom UI metadata where practical.

Stage B: Macro Management

- List macros where supported.
- Inspect accessible macro modules.
- Import and export macro modules.
- Record common editing actions.
- Manage local automation scripts.

Stage C: Runtime Compatibility

Investigate a practical subset of VBA execution.

Prioritize common Word object-model operations:

- Documents.
- ActiveDocument.
- Selection.
- Range.
- Paragraphs.
- Styles.
- Tables.
- Sections.
- Headers.
- Footers.
- Bookmarks.
- Find.
- Replace.
- Formatting.
- Loops.
- Conditional statements.

Do not claim complete VBA compatibility.

Disable untrusted macros by default.

Never automatically execute macros imported from documents.

Preserve unsupported macro content without executing it.

50. Modern Automation and Add-ins

Create a safe, documented automation system.

Evaluate:

- Sandboxed JavaScript.
- Sandboxed Python where practical.
- WebAssembly.
- Rust-compatible scripting solutions.

Expose a document-editing API.

Allow authorized scripts to:

- Create documents.
- Edit text.
- Apply styles.
- Insert tables.
- Insert images.
- Insert charts.
- Generate reports.
- Update fields.
- Perform mail merge.
- Refresh connected data.
- Export PDF.
- Batch-process documents.

Preserve existing functional CLI and MCP integrations.

Use explicit filesystem and network permissions.

Do not allow untrusted documents to execute arbitrary scripts automatically.

51. Keyboard Shortcuts

Preserve familiar Microsoft Word keyboard workflows.

Verify shortcut behavior against official Microsoft documentation.

Support common actions including:

- Ctrl+N: New document.
- Ctrl+O: Open.
- Ctrl+S: Save.
- Ctrl+Shift+S: Save As or supported equivalent.
- Ctrl+P: Print.
- Ctrl+C: Copy.
- Ctrl+X: Cut.
- Ctrl+V: Paste.
- Ctrl+Alt+V: Paste Special.
- Ctrl+Z: Undo.
- Ctrl+Y: Redo.
- Ctrl+A: Select All.
- Ctrl+B: Bold.
- Ctrl+I: Italic.
- Ctrl+U: Underline.
- Ctrl+L: Align Left.
- Ctrl+E: Center.
- Ctrl+R: Align Right.
- Ctrl+J: Justify.
- Ctrl+F: Find.
- Ctrl+H: Replace.
- Ctrl+G: Go To.
- Ctrl+K: Insert hyperlink.
- Ctrl+Enter: Page break.
- Shift+Enter: Line break.
- Ctrl+Home: Start of document.
- Ctrl+End: End of document.
- Ctrl+Arrow: Navigate words or paragraphs according to context.
- Ctrl+Shift+Arrow: Extend selection.
- Ctrl+1: Single spacing.
- Ctrl+2: Double spacing.
- Ctrl+5: 1.5 line spacing.
- Ctrl+Shift+L: Apply default bullet list.
- Shift+F3: Change case.
- F7: Proofing.
- F9: Update selected fields.

Implement context-sensitive shortcuts and familiar ribbon Alt-key navigation where practical.

Provide customizable keyboard shortcuts.

52. Accessibility

Implement accessible document editing.

Support:

- Keyboard navigation.
- Accessible control labels.
- Screen reader compatibility where practical.
- Focus indicators.
- High contrast mode.
- Scalable interface text.
- Alternative text.
- Heading hierarchy.
- Document language.
- Table headers.
- Reading order.
- Color contrast analysis.
- Accessibility Checker.

Preserve accessibility information in imported documents.

Provide accessible PDF output where technically feasible.

Do not falsely claim accessibility certification without appropriate testing.

53. Autosave and Crash Recovery

Implement reliable local-first autosave.

Support:

- Automatic recovery snapshots.
- Configurable autosave intervals.
- Recovery of unsaved documents.
- Recovery after crashes.
- Local version history.
- Restore previous version.
- Backup management.
- Interrupted-save recovery.
- Session restoration.

Every document-close and application-quit operation must detect unsaved changes.

Provide:

- Save.
- Don't Save.
- Cancel.

Recovery snapshots must not silently overwrite original files.

Test application termination during editing and during save operations.

Prevent accidental loss of long editing sessions.

54. Local-First Architecture and Privacy

The application must work completely offline.

Requirements:

- No mandatory account.
- No mandatory cloud storage.
- No mandatory internet connection.
- No mandatory subscription.
- No advertisements.
- No hidden telemetry.
- No forced AI integration.
- No external backend required for core functionality.

Treat documents as confidential user data.

Do not upload:

- Documents.
- Document text.
- Comments.
- Tracked changes.
- Embedded images.
- Embedded spreadsheets.
- Fonts.
- Personal information.
- Metadata.

External services must be optional and explicitly authorized.

Allow users to inspect and manage all network-enabled features.

55. Document Security

Treat imported documents as untrusted input.

Protect against:

- Malformed ZIP archives.
- ZIP bombs.
- Malformed XML.
- Unsafe external entities.
- Path traversal.
- Malicious SVG.
- Unsafe hyperlinks.
- Malicious macros.
- Unsafe OLE objects.
- Untrusted external connections.
- Memory exhaustion.
- Malicious embedded content.

Do not automatically execute imported code.

Require authorization before opening external connections.

Implement Protected View or equivalent safe-opening behavior where practical.

Support:

- Read-only mode.
- Restrict Editing.
- Protected forms.
- Document passwords.
- File encryption using established libraries where supported.
- Document Inspector.
- Metadata inspection.
- Optional removal of personal information.

Clearly distinguish editing restrictions from actual file encryption.

Do not weaken existing upstream security controls.

56. Performance and Resource Optimization

Preserve WordCraft's native Rust performance advantages.

Optimize:

- Startup time.
- Document loading.
- Text insertion.
- Text selection.
- Incremental pagination.
- Incremental layout recalculation.
- Scrolling.
- Font rendering.
- Image decoding.
- Table layout.
- Long documents.
- Clipboard operations.
- Undo history.
- PDF export.
- Print rendering.
- Multiple document windows.

Implement:

- Lazy page rendering where safe.
- Page caching.
- Bounded resource caches.
- Efficient image storage.
- Resource deduplication.
- Background processing.
- Memory-pressure handling.
- GPU rendering where appropriate.
- CPU fallback where practical.

Benchmark:

- 1-page documents.
- 10-page documents.
- 50-page documents.
- 100-page documents.
- 500-page documents.
- 1,000-page documents.
- Large image-heavy documents.
- Complex table-heavy documents.

Measure:

- Startup time.
- Open time.
- Save time.
- Memory consumption.
- Typing latency.
- Scroll performance.
- Pagination time.
- PDF export time.

Do not claim superiority over Microsoft Word without measured evidence.

57. Windows Integration

Prioritize Windows 11.

Support Windows 10 where practical.

Implement:

- Native application windows.
- File associations.
- Open With integration.
- Drag-and-drop document opening.
- Multiple document windows.
- Recent documents.
- Native file dialogs.
- System fonts.
- Windows clipboard.
- Native printing.
- High-DPI displays.
- Multiple monitors.
- Windows Snap layouts.
- Taskbar integration.
- Installer.
- Portable version.
- Clean uninstall.

Provide Windows x64 builds.

Provide Windows ARM64 builds where practical.

Preserve existing macOS and Linux compatibility wherever feasible.

58. Tsuki Office Suite Integration

Design a shared integration architecture for:

- Tsuki Docs.
- Tsuki Sheets.
- Tsuki Slides.

Maintain consistent:

- Branding.
- Interface principles.
- Keyboard workflows.
- Themes.
- Font settings.
- Brand kits.
- Privacy settings.
- Local file handling.
- Update architecture.
- Automation interfaces.

Support copying between applications while preserving editable content.

Examples:

- Copy tables from Tsuki Sheets to Tsuki Docs.
- Copy charts from Tsuki Sheets to Tsuki Docs.
- Insert spreadsheet data into reports.
- Convert document outlines into Tsuki Slides presentations.
- Insert slide images into documents.
- Reuse shared corporate templates.

All applications must remain independently usable.

Do not make Tsuki Docs dependent on unfinished Tsuki Sheets or Tsuki Slides functionality.

59. Professional Settings

Create a complete settings interface.

Include:

- General.
- Appearance.
- Fonts.
- Default document settings.
- Page layout.
- Save.
- Autosave.
- Backup.
- Proofing.
- Language.
- Regional settings.
- Advanced editing.
- Clipboard.
- Printing.
- PDF export.
- File formats.
- Security.
- Privacy.
- Macros.
- Automation.
- Optional AI.
- Keyboard shortcuts.
- Performance.

Allow users to configure:

- Default font.
- Default point size.
- Default paragraph spacing.
- Default line spacing.
- Default page size.
- Default margins.
- Default language.
- Default styles.
- Default save format.
- Default template.
- Default proofing behavior.

Support English and Arabic interfaces.

Preserve settings across application restarts and updates.

60. Development Environment Constraints

The local development environment may have approximately 1 GB of RAM.

Do not begin by repeatedly attempting resource-intensive full builds on an unsuitable machine.

Inspect:

- RAM.
- CPU.
- Storage.
- Operating system.
- Rust toolchain.
- Cargo version.
- Required native libraries.
- Build caches.
- Upstream CI workflows.
- Existing release artifacts.

Reuse WordCraft's existing build architecture.

Investigate:

- Reduced Cargo parallelism.
- Targeted package builds.
- Minimal debug symbols.
- Dependency caching.
- Incremental compilation.
- Compiler caching.
- Existing GitHub Actions workflows.
- Windows CI runners.
- Linux CI runners.
- Authorized alternative build environments.

Run focused tests locally where practical.

Use CI for complete Windows release builds when necessary.

Verify actual free CI limitations before selecting a build strategy.

Do not assume free CI resources are unlimited.

Do not purchase cloud infrastructure or other paid services without explicit authorization.

Do not replace the native application with a web editor because compiling Rust is difficult.

If compilation is blocked:

- Continue implementing modules.
- Run available targeted checks.
- Preserve build logs.
- Document exact failures.
- Produce reproducible build scripts.
- Identify remaining infrastructure requirements.

Never claim an executable exists unless it has actually been generated.

61. Upstream Synchronization

Maintain a clean relationship with upstream WordCraft.

Implement:

- Upstream Git remote.
- Dedicated Tsuki Docs branches.
- Traceable commit history.
- Modular patches.
- Separate branding changes.
- Separate compatibility fixes.
- Separate security fixes.
- Upstream update documentation.
- Merge conflict management.
- Regression testing after upstream updates.

Reuse upstream improvements where appropriate.

Do not rewrite functioning modules unnecessarily.

Where relevant fixes are implemented in shared craft-libs dependencies, evaluate whether contributing or synchronizing those fixes upstream is preferable to maintaining incompatible local copies.

Preserve compatibility with the existing Rust architecture.

62. Testing Requirements

Create comprehensive automated and manual testing.

Unit Tests

Test:

- Text editing.
- Document structure.
- Text shaping.
- Font metrics.
- Paragraph formatting.
- Styles.
- Lists.
- Tables.
- Sections.
- Page breaks.
- Fields.
- Numbering.
- References.
- XML parsing.
- Relationship handling.

Integration Tests

Test:

- Open DOCX.
- Save DOCX.
- Reopen DOCX.
- Create documents.
- Edit existing documents.
- Copy and paste.
- Undo and redo.
- Table editing.
- Image insertion.
- Floating object placement.
- Style editing.
- Track Changes.
- Comments.
- Mail merge.
- PDF export.
- Printing.
- Crash recovery.

Visual Tests

Test:

- Pagination.
- Font sizes.
- Font rendering.
- Line breaks.
- Paragraph spacing.
- Headers and footers.
- Tables.
- Images.
- Shapes.
- Arabic documents.
- Mixed-language documents.
- High-DPI displays.

Real-World Compatibility Tests

Use appropriately licensed or explicitly authorized files containing:

- Business reports.
- Contracts.
- Academic papers.
- Long technical manuals.
- Complex tables.
- Multiple sections.
- Embedded images.
- Charts.
- SmartArt.
- Equations.
- Comments.
- Tracked changes.
- Mail merge fields.
- Arabic content.
- Complex styles.
- VBA projects.

Run each file through:

1. Open.
2. Inspect.
3. Render.
4. Edit.
5. Save a separate copy.
6. Reopen.
7. Compare text.
8. Compare formatting.
9. Compare page structure.
10. Compare document objects.
11. Compare preserved unsupported content.
12. Verify opening in Microsoft Word where legitimate access is available.

Do not rely solely on documents generated by WordCraft itself.

Security Tests

Test:

- Malformed documents.
- ZIP bombs.
- XML parsing restrictions.
- Unsafe macros.
- Path traversal.
- MCP filesystem boundaries.
- Unauthorized reads.
- Unauthorized writes.
- Malicious embedded content.

Never fabricate test results.

Clearly distinguish verified results from untested expectations.

63. Feature Parity Matrix

Create FEATURE_PARITY_MATRIX.md.

Compare:

- Microsoft Word 365.
- Original WordCraft baseline.
- Current Tsuki Docs implementation.

Classify every major feature as:

- Fully implemented and verified.
- Implemented but requires further testing.
- Partially implemented.
- Preserved but not editable.
- Unsupported.
- Dependent on external services.
- Planned.

Maintain separate assessments for:

- DOCX compatibility.
- Pagination.
- Typography.
- Editing.
- Styles.
- Tables.
- Images.
- Floating objects.
- References.
- Track Changes.
- Comments.
- Mail Merge.
- Proofing.
- Arabic.
- Printing.
- PDF.
- Macros.
- Automation.
- Security.

Provide actual test evidence.

Do not invent an overall Microsoft Word compatibility percentage.

A visible ribbon command does not count as a completed feature.

64. Development Roadmap

Phase 0 — Source Audit

- Obtain latest suitable WordCraft source.
- Verify licensing.
- Review architecture.
- Review actual user feedback.
- Review security issues.
- Inspect upstream fixes.
- Establish baseline builds and tests.
- Create compatibility matrices.

Phase 1 — Critical Stability and Security

- Fix reproducible crashes.
- Fix document corruption.
- Fix data loss.
- Improve safe saving.
- Improve DOCX round-trip preservation.
- Secure MCP automation.
- Improve crash recovery.
- Add regression tests.

Phase 2 — Word Compatibility

- Improve pagination.
- Improve typography.
- Improve paragraph formatting.
- Improve styles.
- Improve lists.
- Improve tables.
- Improve floating objects.
- Improve image positioning.
- Improve Arabic and RTL.
- Improve headers and footers.

Phase 3 — Professional Writing

- Improve Track Changes.
- Improve comments.
- Improve references.
- Improve fields.
- Improve equations.
- Improve multilingual proofing.
- Improve Mail Merge.
- Improve native printing.
- Improve PDF export.

Phase 4 — Productivity Features

- Brand Kits.
- Templates.
- Document Compare.
- Document Health Check.
- Contract Review.
- Data-driven documents.
- Batch document generation.
- Tsuki Office integration.

Phase 5 — Competitive Features

- Tsuki Designer.
- One-click document redesign.
- Advanced automation.
- Optional AI.
- Enhanced Markdown.
- Additional export formats.

Phase 6 — Release Readiness

- Security review.
- Performance benchmarks.
- Visual comparison.
- Microsoft Word compatibility testing.
- Installer generation.
- Portable build generation.
- Documentation.
- Rele

---

## Message 2 (continuation, sections 58-68, as sent)

Tsuki Docs — Continuation of the Original Project Requirements

This message continues the previous Tsuki Docs prompt, which may have been truncated due to WhatsApp's character limit.

Treat both messages as one unified project specification. Merge overlapping requirements without duplicating implementation. Do not restart the project or discard any previous requirements.

58. Tsuki Office Suite Integration

Design a shared integration architecture for:

- Tsuki Docs.
- Tsuki Sheets.
- Tsuki Slides.

Maintain consistent:

- Branding.
- Interface principles.
- Keyboard workflows.
- Themes.
- Font settings.
- Brand kits.
- Privacy settings.
- Local file handling.
- Update architecture.
- Automation interfaces.

Support copying between applications while preserving editable content.

Examples:

- Copy tables from Tsuki Sheets to Tsuki Docs.
- Copy charts from Tsuki Sheets to Tsuki Docs.
- Insert spreadsheet data into reports.
- Convert document outlines into Tsuki Slides presentations.
- Insert slide images into documents.
- Reuse shared corporate templates.

All applications must remain independently usable.

Do not make Tsuki Docs dependent on unfinished Tsuki Sheets or Tsuki Slides functionality.

59. Professional Settings

Create a complete settings interface.

Include:

- General.
- Appearance.
- Fonts.
- Default document settings.
- Page layout.
- Save.
- Autosave.
- Backup.
- Proofing.
- Language.
- Regional settings.
- Advanced editing.
- Clipboard.
- Printing.
- PDF export.
- File formats.
- Security.
- Privacy.
- Macros.
- Automation.
- Optional AI.
- Keyboard shortcuts.
- Performance.

Allow users to configure:

- Default font.
- Default point size.
- Default paragraph spacing.
- Default line spacing.
- Default page size.
- Default margins.
- Default language.
- Default styles.
- Default save format.
- Default template.
- Default proofing behavior.

Support English and Arabic interfaces.

Preserve settings across application restarts and updates.

60. Development Environment Constraints

The local development environment may have approximately 1 GB of RAM.

Do not begin by repeatedly attempting resource-intensive full builds on an unsuitable machine.

Inspect:

- RAM.
- CPU.
- Storage.
- Operating system.
- Rust toolchain.
- Cargo version.
- Required native libraries.
- Build caches.
- Upstream CI workflows.
- Existing release artifacts.

Reuse WordCraft's existing build architecture.

Investigate:

- Reduced Cargo parallelism.
- Targeted package builds.
- Minimal debug symbols.
- Dependency caching.
- Incremental compilation.
- Compiler caching.
- Existing GitHub Actions workflows.
- Windows CI runners.
- Linux CI runners.
- Authorized alternative build environments.

Run focused tests locally where practical.

Use CI for complete Windows release builds when necessary.

Verify actual free CI limitations before selecting a build strategy.

Do not assume free CI resources are unlimited.

Do not purchase cloud infrastructure or other paid services without explicit authorization.

Do not replace the native application with a web editor because compiling Rust is difficult.

If compilation is blocked:

- Continue implementing modules.
- Run available targeted checks.
- Preserve build logs.
- Document exact failures.
- Produce reproducible build scripts.
- Identify remaining infrastructure requirements.

Never claim an executable exists unless it has actually been generated.

61. Upstream Synchronization

Maintain a clean relationship with upstream WordCraft.

Implement:

- Upstream Git remote.
- Dedicated Tsuki Docs branches.
- Traceable commit history.
- Modular patches.
- Separate branding changes.
- Separate compatibility fixes.
- Separate security fixes.
- Upstream update documentation.
- Merge conflict management.
- Regression testing after upstream updates.

Reuse upstream improvements where appropriate.

Do not rewrite functioning modules unnecessarily.

Where relevant fixes are implemented in shared craft-libs dependencies, evaluate whether contributing or synchronizing those fixes upstream is preferable to maintaining incompatible local copies.

Preserve compatibility with the existing Rust architecture.

62. Testing Requirements

Create comprehensive automated and manual testing.

Unit Tests

Test:

- Text editing.
- Document structure.
- Text shaping.
- Font metrics.
- Paragraph formatting.
- Styles.
- Lists.
- Tables.
- Sections.
- Page breaks.
- Fields.
- Numbering.
- References.
- XML parsing.
- Relationship handling.

Integration Tests

Test:

- Open DOCX.
- Save DOCX.
- Reopen DOCX.
- Create documents.
- Edit existing documents.
- Copy and paste.
- Undo and redo.
- Table editing.
- Image insertion.
- Floating object placement.
- Style editing.
- Track Changes.
- Comments.
- Mail merge.
- PDF export.
- Printing.
- Crash recovery.

Visual Tests

Test:

- Pagination.
- Font sizes.
- Font rendering.
- Line breaks.
- Paragraph spacing.
- Headers and footers.
- Tables.
- Images.
- Shapes.
- Arabic documents.
- Mixed-language documents.
- High-DPI displays.

Real-World Compatibility Tests

Use appropriately licensed or explicitly authorized files containing:

- Business reports.
- Contracts.
- Academic papers.
- Long technical manuals.
- Complex tables.
- Multiple sections.
- Embedded images.
- Charts.
- SmartArt.
- Equations.
- Comments.
- Tracked changes.
- Mail merge fields.
- Arabic content.
- Complex styles.
- VBA projects.

Run each file through:

1. Open.
2. Inspect.
3. Render.
4. Edit.
5. Save a separate copy.
6. Reopen.
7. Compare text.
8. Compare formatting.
9. Compare page structure.
10. Compare document objects.
11. Compare preserved unsupported content.
12. Verify opening in Microsoft Word where legitimate access is available.

Do not rely solely on documents generated by WordCraft itself.

Security Tests

Test:

- Malformed documents.
- ZIP bombs.
- XML parsing restrictions.
- Unsafe macros.
- Path traversal.
- MCP filesystem boundaries.
- Unauthorized reads.
- Unauthorized writes.
- Malicious embedded content.

Never fabricate test results.

Clearly distinguish verified results from untested expectations.

63. Feature Parity Matrix

Create FEATURE_PARITY_MATRIX.md.

Compare:

- Microsoft Word 365.
- Original WordCraft baseline.
- Current Tsuki Docs implementation.

Classify every major feature as:

- Fully implemented and verified.
- Implemented but requires further testing.
- Partially implemented.
- Preserved but not editable.
- Unsupported.
- Dependent on external services.
- Planned.

Maintain separate assessments for:

- DOCX compatibility.
- Pagination.
- Typography.
- Editing.
- Styles.
- Tables.
- Images.
- Floating objects.
- References.
- Track Changes.
- Comments.
- Mail Merge.
- Proofing.
- Arabic.
- Printing.
- PDF.
- Macros.
- Automation.
- Security.

Provide actual test evidence.

Do not invent an overall Microsoft Word compatibility percentage.

A visible ribbon command does not count as a completed feature.

64. Development Roadmap

Phase 0 — Source Audit

- Obtain latest suitable WordCraft source.
- Verify licensing.
- Review architecture.
- Review actual user feedback.
- Review security issues.
- Inspect upstream fixes.
- Establish baseline builds and tests.
- Create compatibility matrices.

Phase 1 — Critical Stability and Security

- Fix reproducible crashes.
- Fix document corruption.
- Fix data loss.
- Improve safe saving.
- Improve DOCX round-trip preservation.
- Secure MCP automation.
- Improve crash recovery.
- Add regression tests.

Phase 2 — Word Compatibility

- Improve pagination.
- Improve typography.
- Improve paragraph formatting.
- Improve styles.
- Improve lists.
- Improve tables.
- Improve floating objects.
- Improve image positioning.
- Improve Arabic and RTL.
- Improve headers and footers.

Phase 3 — Professional Writing

- Improve Track Changes.
- Improve comments.
- Improve references.
- Improve fields.
- Improve equations.
- Improve multilingual proofing.
- Improve Mail Merge.
- Improve native printing.
- Improve PDF export.

Phase 4 — Productivity Features

- Brand Kits.
- Templates.
- Document Compare.
- Document Health Check.
- Contract Review.
- Data-driven documents.
- Batch document generation.
- Tsuki Office integration.

Phase 5 — Competitive Features

- Tsuki Designer.
- One-click document redesign.
- Advanced automation.
- Optional AI.
- Enhanced Markdown.
- Additional export formats.

Phase 6 — Release Readiness

- Security review.
- Performance benchmarks.
- Visual comparison.
- Microsoft Word compatibility testing.
- Installer generation.
- Portable build generation.
- Documentation.
- Release packaging.

Complete and verify each milestone.

Do not postpone critical compatibility and security fixes in favor of cosmetic changes.

65. Autonomous Agent Instructions

You are acting as a senior Rust engineer, word-processing software architect, OOXML specialist, typography engineer, document-layout engineer, application security engineer, and software quality engineer.

Your responsibility is to implement the actual application, not merely describe how to build it.

You must:

- Obtain the existing source code.
- Inspect the architecture.
- Preserve working functionality.
- Reproduce reported defects.
- Fix confirmed defects.
- Implement missing capabilities.
- Write complete source code.
- Execute available build commands.
- Run tests.
- Inspect failures.
- Resolve compilation errors.
- Improve performance.
- Maintain security.
- Generate actual build artifacts.

Do not:

- Start from scratch unnecessarily.
- Replace WordCraft with a web editor.
- Replace the document engine with a basic rich-text component.
- Remove existing working features.
- Create fake implementations.
- Add decorative buttons that do nothing.
- Flatten editable documents into images.
- Ignore failed tests.
- Hide compatibility problems.
- Fabricate benchmarks.
- Claim complete Microsoft Word compatibility.
- Stop after changing the branding.
- Abandon difficult features without investigating practical alternatives.

Make routine implementation decisions independently.

Request authorization only when genuinely required.

Do not purchase external services without permission.

If token or context limits are approaching, persist all project progress and next steps.

Resume from the existing project state rather than starting over.

66. Persistent Project Documentation

Maintain the following files:

- PROJECT_STATUS.md
- TASKS.md
- CHANGELOG.md
- ARCHITECTURE.md
- USER_FEEDBACK.md
- BUG_TRACKER.md
- UPSTREAM_SYNC.md
- FEATURE_PARITY_MATRIX.md
- DOCX_COMPATIBILITY.md
- PAGINATION_REPORT.md
- FONT_COMPATIBILITY.md
- RTL_COMPATIBILITY.md
- PRINT_COMPATIBILITY.md
- MCP_SECURITY_REPORT.md
- PERFORMANCE_REPORT.md
- SECURITY_REPORT.md
- TEST_REPORT.md
- KNOWN_LIMITATIONS.md
- BUILD_GUIDE.md
- LICENSES.md

Update these files after each significant milestone.

For every completed feature, document:

- Implementation.
- Relevant source files.
- Test coverage.
- Actual results.
- Remaining limitations.

67. Release Acceptance Criteria

The application may only be described as production-ready when:

- It installs and launches successfully on Windows.
- It uses the actual WordCraft native Rust foundation.
- Existing working functionality is preserved.
- Supported DOCX documents open correctly.
- Saved DOCX documents are structurally valid.
- Documents are not silently corrupted.
- Unsupported content is not silently removed.
- Text remains editable.
- Tables remain editable.
- Supported images and objects remain correctly positioned.
- Styles are preserved.
- Fonts render correctly.
- Arabic text renders correctly.
- Supported pagination behavior is verified.
- Headers and footers work.
- Track Changes works.
- Comments work.
- Supported references and fields work.
- Mail Merge works.
- PDF export works.
- Printing works.
- Autosave and recovery work.
- Automation permissions are secure by default.
- Confirmed critical security vulnerabilities are resolved.
- Required regression tests pass.
- Actual release artifacts exist.

Advanced capabilities must have separate readiness criteria.

Do not advertise incomplete features as fully functional.

68. Final Deliverables

Provide:

1. Complete modified WordCraft source code.
2. Traceable upstream fork and commit history.
3. Original Tsuki Docs branding.
4. Windows x64 executable.
5. Windows installer.
6. Portable Windows package.
7. ARM64 package where supported.
8. Reproducible build scripts.
9. GitHub Actions workflows.
10. Automated tests.
11. Regression test documents.
12. DOCX compatibility reports.
13. Pagination comparison reports.
14. Font compatibility reports.
15. Arabic compatibility reports.
16. User feedback resolution report.
17. Microsoft Word feature parity matrix.
18. Performance benchmark results.
19. Security review.
20. MCP permission and security documentation.
21. License documentation.
22. User guide.
23. Developer guide.
24. Known limitations.
25. Upstream update instructions.
26. Release notes.
27. Downloadable artifacts with SHA-256 checksums.

The final objective is not merely to create another application that resembles Microsoft Word.

The objective is to create a dependable, professional, privacy-focused word processor that users can trust with real business documents, complex reports, legal contracts, academic documents, Arabic content, and corporate templates.

Begin implementation immediately.

First obtain and audit the latest WordCraft source, establish the baseline, investigate current user feedback, verify security issues, reproduce critical defects, and begin fixing them.

Do not respond with only a plan.

Prioritize document integrity, security, Microsoft Word compatibility, professional editing, and verified functionality.

Build Tsuki Docs as a real product belonging to the Tsuki Studio software ecosystem.

Final Prompt Integrity Check

The complete original specification consists of 68 numbered sections.

Combine the previous message and this continuation into a persistent MASTER_REQUIREMENTS.md file.

Check whether all 68 sections are present. If any sections are missing because of message truncation, identify their exact section numbers.

Do not discard any requirement from the original specification.

Maintain a persistent implementation checklist linked to every requirement.

Continue development from the existing project state.
