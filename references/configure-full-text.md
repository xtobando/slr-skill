# Configure full-text handling

**Ask.** Identify permitted sources for PDFs and whether scans, tables, plots, equations, or supplementary files matter to the research question.

**Apply.** Use the retrieval and PDF reading guide. Preserve the original PDF and physical page numbers. Use read-pdf visual and crop options when the evidence requires page inspection. For a supported Docling installation, set OCR or table processing in the workspace conversion.yaml. Confirm the intended OCR options against the installed Docling version. Record retrieval failures and preserve source identifiers. Attach the original and page-linked text to the same report during a formal review.

**Extend.** Inspect pdf_retrieval.py for public retrieval, pdf_reader.py and visual_pdf.py for conversion, and integrations.py for Docling under scripts/slr_workbench. For a new format, retain a source hash and an inspectable locator. Use authorized copies for restricted sources.

**Verify.** Compare a representative page with its converted text and figures. Record parsing gaps and whether a human checked the evidence. Test page mapping on scans and native text when both occur in the project.
