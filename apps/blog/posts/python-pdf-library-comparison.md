---
title: "Python PDF libraries compared: pypdf vs PyMuPDF vs pdfplumber vs Docling and more"
seo_title: "Python PDF Libraries Tested: pypdf vs PyMuPDF vs pdfplumber"
description: >-
  We gave seven Python libraries the same PDFs on January 2, 2027: three-column pages, two tables,
  a scan, a filled tax form and a page with hidden text. Five returned nothing for the scan without
  raising an error, and most passed hidden text straight through.
meta_description: We ran seven Python PDF libraries on the same columns, tables, scan, form and hidden text. See what each one lost, plus install size, speed and license.
published_at: 2027-01-02T15:50:00+03:00
updated_at: 2027-01-02T15:50:00+03:00
author: Browse Awesome Team
author_type: Organization
heading_anchors: true
categories:
  - Python
  - Repository evaluation
tags:
  - Python
  - PDF
  - PyMuPDF
  - Docling
keywords:
  - python pdf library comparison
  - pypdf vs pymupdf vs pdfplumber
  - extract text from pdf python
  - docling vs markitdown
  - pymupdf license
faq:
  - question: Why does my PDF return empty text in Python?
    answer: >-
      The page is probably a scan, which is a picture with no text in it. In our test pypdf,
      pdfplumber, pypdfium2, MarkItDown and a default PyMuPDF install all returned an empty string
      for a scanned page, without raising an error. You need OCR. LiteParse ran it by default, and
      PyMuPDF did after we installed the rapidocr package.
  - question: Is PyMuPDF free for commercial use?
    answer: >-
      It can be, if your use meets the terms of the AGPL. PyMuPDF is offered under the AGPL or a
      paid license from Artifex, and its docs tell you to contact Artifex if you can't meet the AGPL's
      requirements. pypdf, pdfplumber, pypdfium2, LiteParse, MarkItDown and Docling use permissive
      licenses for their code.
  - question: What is the difference between pypdf and PyPDF2?
    answer: >-
      They are the same project. PyPDF2 stopped at version 3.0.1 in December 2022 and development
      moved back to the name pypdf, which reached 7.4.2 in December 2026. Install pypdf.
  - question: Which Python library is best for extracting tables from a PDF?
    answer: >-
      For tables with drawn lines, pdfplumber, PyMuPDF, LiteParse and Docling all returned every cell
      in our test, and pdfplumber lets you adjust how it finds lines. For tables without lines, PyMuPDF and LiteParse got both of ours right.
      Check your own files, because results changed with small differences in layout.
  - question: How do I fix Docling's weights_only error?
    answer: >-
      Install PyTorch below 2.16, for example with pip install docling "torch<2.16". PyTorch 2.16
      refuses to load the OCR models that Docling uses by default. The Docling issue was still open
      on January 2, 2027.
---

**For plain text from ordinary PDFs, start with pypdf: it's small, permissively licensed and can also split and merge files. Use pdfplumber when you need tables with drawn lines as Python lists under a permissive license. If you want Markdown for a language model, try LiteParse first, because it's the only one that handled all five of our basic files on a default install. PyMuPDF did as well once we added OCR, but check that its AGPL license suits you. Choose Docling when you can afford a large install and slow pages.**

We ran all seven on the same files on January 2, 2027, each in its own environment with default settings. Two things have changed recently that older comparisons miss: PyMuPDF 2.0 absorbed PyMuPDF4LLM in October, and a fresh Docling install currently fails on any page where it runs OCR, which includes many ordinary pages with images.

## What each library got right

| Library | Columns | Lined table | Unlined table | Scan | Form values |
| --- | --- | --- | --- | --- | --- |
| pypdf | Yes | Text only | Text only | **Empty** | Separate call |
| pdfplumber | **Mixed** | Yes | **Not found** | **Empty** | Extra code |
| pypdfium2 | Yes | Text only | Text only | **Empty** | Extra step |
| PyMuPDF | Yes | Yes | Yes | **Empty** | Yes |
| LiteParse | Yes | Yes | Yes | Yes | Yes |
| MarkItDown | Yes | **Split** | **Split** | **Empty** | **Missing** |
| Docling | Yes | Yes | **Lost** | **Failed** | **Failed** |

- **Columns:** the first page of a [three-column Federal Register rule](https://www.govinfo.gov/content/pkg/FR-2026-12-30/pdf/2026-26549.pdf). "Yes" means sentences that continue in the next column came out whole. By default pdfplumber reads straight across the page, so it mixed the columns. `extract_text(use_text_flow=True)` fixed that on this file. It follows the order stored in the PDF, so check it on yours.
- **Tables:** a five-column invoice we made, once with drawn lines and once without. One description wraps onto a second line and one quantity is blank. "Text only" means the words came out, but the library has no table feature.
- **Scan:** the same invoice as a picture.
- **Form values:** an [IRS W-9](https://www.irs.gov/pub/irs-pdf/fw9.pdf) with two fields filled in. "Missing" means the form's labels came out but the answers didn't. PyMuPDF returned the answers, but inside one crowded table cell.

For PyMuPDF the table shows `to_markdown()`. We used Markdown output for LiteParse too. Docling's two failures come from the bug described below: with PyTorch 2.15 it read the scan and returned both form answers.

**One invoice isn't a benchmark.** On a second table, a nine-row sales report with a single line under the header, MarkItDown and Docling were both correct. What broke MarkItDown on the invoice was the wrapped description: it cut the table in two. So test with your own worst file, not your neatest one.

## A scanned page can vanish without an error

This is the failure to plan for. We joined the invoice and its scan into a two-page PDF. pypdf, pdfplumber, pypdfium2, MarkItDown and PyMuPDF returned page one and said nothing about page two. PyMuPDF did print a general tip that an OCR package was missing.

If you use pypdf, check for empty pages yourself:

```python
from pypdf import PdfReader

reader = PdfReader("mixed.pdf")
empty = [n for n, page in enumerate(reader.pages, 1) if not page.extract_text().strip()]
print("Pages with no text:", empty)
```

That printed `Pages with no text: [2]`. It will also list pages that are blank on purpose.

**Docling has a live bug that does the same.** A fresh `pip install docling` on January 2 gave us Docling 2.159.2 with PyTorch 2.16.0, which refuses to load the OCR models Docling picks by default. A fully scanned file raised an error. Our two-page file didn't: `convert()` returned normally with page two gone, and only the log and `result.status` showed a problem. It isn't only scans: our W-9 lost its first page, answers included. The cause is described in [Docling issue 6013](https://github.com/docling-project/docling/issues/6013), and a [fix is proposed](https://github.com/docling-project/docling/pull/6158) but not merged.

Until then, pin PyTorch:

```bash
pip install docling "torch<2.16"
```

With PyTorch 2.15, Docling read the scan and rebuilt its table correctly. Installing `onnxruntime` next to PyTorch 2.16 also worked. Whatever version you use, check the status:

```python
from docling.datamodel.base_models import ConversionStatus
from docling.document_converter import DocumentConverter

result = DocumentConverter().convert("mixed.pdf")
if result.status != ConversionStatus.SUCCESS:
    raise RuntimeError([error.error_message for error in result.errors])
print(result.document.export_to_markdown())
```

## Hidden text goes straight through

A PDF can hold text that no reader sees. That matters if you send the result to a language model, because someone can hide instructions in a résumé or an invoice. We made a page with five kinds of hidden text and checked which ones each library returned.

| Hidden text | Who returned it |
| --- | --- |
| White on white | All except PyMuPDF's Markdown |
| Invisible text mode | All except PyMuPDF's Markdown and LiteParse |
| One-point letters | All except PyMuPDF's Markdown |
| Below the page edge | pypdf, pdfplumber and MarkItDown |
| Under a black box | **All seven** |

- **PyMuPDF is two tools here.** `to_markdown()` left out the first four. The plain `get_text()` returned everything except the text below the page edge.
- **A black box is not a redaction.** Every library read the salary we had covered. PyMuPDF marked it with `<mark>` tags, which at least shows something was there. To remove text, use a tool that deletes it from the file.
- **Don't treat any of these as a security filter.** We tried one simple page. If the source is untrusted, limit what the model can do with the text.

These are default results, and settings change them. pypdfium2's `get_text_range()` also returned the text below the page edge, and PyMuPDF's `to_markdown(invisible_text="KEEP", use_ocr=False)` brought back the white and invisible lines. Docling's results come from the PyTorch 2.15 install, because the default one failed on this page.

## Install size and speed

| Library | Packages | Size on disk | Time per page |
| --- | ---: | ---: | ---: |
| pypdf | 1 | 2 MB | 11 ms |
| pypdfium2 | 1 | 9 MB | 5 ms |
| LiteParse | 1 | 36 MB | 55 ms |
| pdfplumber | 8 | 55 MB | 226 ms |
| MarkItDown | 25 | 190 MB | 235 ms |
| PyMuPDF | 12 | 251 MB | 5 or 713 ms |
| Docling | 127 | 6.1 GB | 1,800 ms |

Time is the median of three runs on a [76-page Federal Register document](https://www.govinfo.gov/content/pkg/FR-2026-12-29/pdf/2026-26468.pdf), divided by pages, on a shared 12-thread Linux server with no GPU. It includes importing the library. Docling had two runs, with the CPU build of PyTorch 2.15. Other jobs were running, so read these as rough sizes, not exact scores.

- **PyMuPDF has two speeds.** `get_text()` took 5 ms a page. `to_markdown()` runs a layout model and took 713 ms.
- **PyMuPDF got bigger.** Version 1.28.2 installed as one 59 MB package. Version 2.3 brings 12 packages, including ONNX Runtime. If you only need `get_text()`, `pymupdf<2` is still on PyPI, but you'd miss later fixes and the better table detection.
- **Docling can be smaller.** By default it brought NVIDIA libraries to a server without a GPU. With the CPU build of PyTorch it took 1.5 GB. Our tests also downloaded about 500 MB of models on first use.

## Which one to choose

### pypdf: a small default for text

[pypdf](https://github.com/py-pdf/pypdf) is written in Python with no required packages on current Python versions. It kept the columns in order, and it can also split, merge and encrypt files:

```python
from pypdf import PdfWriter

writer = PdfWriter()
for path in ["invoice.pdf", "mixed.pdf"]:
    writer.append(path)
writer.write("merged.pdf")
```

**Watch for:** form answers need `reader.get_form_text_fields()`. Files with AES encryption, even those that open without a password, failed until we installed `pypdf[crypto]`.

### pdfplumber: tables with lines

[pdfplumber](https://github.com/jsvine/pdfplumber) gives you the position of every character and line, and returned all 25 cells of our lined invoice:

```python
import pdfplumber

with pdfplumber.open("invoice.pdf") as pdf:
    for table in pdf.pages[0].extract_tables():
        for row in table:
            print(row)
```

**Watch for:** by default it finds tables by their lines. Without lines it found nothing. Its `text` strategy did find the table, but split a heading into `Qty U` and `nit price`, so expect to adjust settings for each document type.

### pypdfium2: fast and permissive

[pypdfium2](https://github.com/pypdfium2-team/pypdfium2) wraps PDFium, the PDF engine in Chrome. Use it for fast text or for turning pages into images without the AGPL.

**Watch for:** it has no table or Markdown output. Form answers only appeared in the text after we called `pdf.init_forms()`, then `page.flatten()`, and loaded the page again. Its README says [PDFium isn't thread-safe](https://github.com/pypdfium2-team/pypdfium2#incompatibility-with-threading), so run parallel work in separate processes.

### PyMuPDF: the widest feature set, with a license to check

[PyMuPDF](https://github.com/pymupdf/PyMuPDF) extracts, draws, edits and redacts. It was the only library besides LiteParse to get both invoice tables and the form right:

```python
import pymupdf

doc = pymupdf.open("invoice.pdf")
print(doc[0].get_text())
print(doc.to_markdown())
```

If you want rows instead of Markdown, `page.find_tables()` returns them as Python lists.

**What changed:** since [version 2.0](https://github.com/pymupdf/PyMuPDF/blob/main/changes.txt) (October 19, 2026), Markdown output is built in. You no longer need `pymupdf4llm`, which is now an empty package. Table detection changed too: `find_tables()` got our unlined invoice right in 2.3 and found nothing in 1.28.2.

**Watch for:** the license is [AGPL or a paid one](https://pymupdf.readthedocs.io/en/latest/about.html#license-and-copyright). If you ship a closed-source product or run a hosted one, read the terms or ask a lawyer before you build on it. For scans, install `rapidocr` as well; our scan then came out as a correct table. Without it, a warning goes to standard output, where it can end up in piped results. In Markdown mode it also dropped some spaces in the W-9, such as "Beforeyou begin".

### LiteParse: Markdown with little to install

[LiteParse](https://github.com/run-llama/liteparse) comes from LlamaIndex, uses PDFium and includes Tesseract for OCR:

```python
from liteparse import LiteParse

result = LiteParse(output_format="markdown").parse("invoice.pdf")
print(result.text)
```

**Watch for:** it's new. The repository dates from February 2026. It changes curly quotes and dashes to plain ones unless you set `normalize_punctuation=False`, and it turned the two W-9 answers into headings. On the scan it read a border as a stray `|` character. The README also recommends the company's paid cloud service for complex documents.

### MarkItDown: many formats, simple PDFs

[MarkItDown](https://github.com/microsoft/markitdown) makes sense when PDFs are only part of a mix with Word, Excel and PowerPoint files. Install `markitdown[pdf]`, because PDF support is optional.

**Watch for:** wrapped table rows, missing form answers and silent scans. There is a [separate OCR plugin](https://github.com/microsoft/markitdown#markitdown-ocr-plugin) that sends images to a language model; we didn't test it.

### Docling: structure, at a cost

[Docling](https://github.com/docling-project/docling) uses layout and table models and returns a structured document, not just text. It was one of two libraries to rejoin "2-" and "year" in "2-year increments", split across two lines. LiteParse was the other.

**Watch for:** the PyTorch bug above, the size, and about two seconds a page without a GPU. It also turned our unlined invoice into loose lines, with every number separated from its item.

## Licenses and activity

From PyPI and the GitHub API on January 2, 2027:

| Project | Latest release | Last commit | Code license | Python |
| --- | --- | --- | --- | --- |
| [pypdf](https://github.com/py-pdf/pypdf) | 7.4.2, Dec 19 | Dec 31 | BSD-3-Clause | 3.10+ |
| [pdfplumber](https://github.com/jsvine/pdfplumber) | 0.11.11, Nov 21 | Nov 21 | MIT | 3.8+ |
| [pypdfium2](https://github.com/pypdfium2-team/pypdfium2) | 5.16.1, Dec 26 | Jan 1 | Apache-2.0 / BSD-3 | 3.6+ |
| [PyMuPDF](https://github.com/pymupdf/PyMuPDF) | 2.3, Dec 18 | Jan 1 | **AGPL-3.0 or paid** | 3.11+ |
| [LiteParse](https://github.com/run-llama/liteparse) | 2.26.0, Dec 17 | Jan 2 | Apache-2.0 | 3.10+ |
| [MarkItDown](https://github.com/microsoft/markitdown) | 0.1.10, Dec 3 | Dec 14 | MIT | 3.10–3.14 |
| [Docling](https://github.com/docling-project/docling) | 2.159.2, Dec 23 | Jan 1 | MIT | 3.10+ |

None is archived. Model files can have their own terms, and Docling's README tells you to check them. We also looked at two popular converters that we didn't test. [Marker](https://github.com/datalab-to/marker#commercial-usage)'s code is Apache-2.0, but its model weights limit free commercial use to companies under $5 million in funding or revenue. [MinerU](https://github.com/opendatalab/MinerU/blob/master/LICENSE.md) adds terms to Apache-2.0: a separate license above 100 million monthly users or $20 million in monthly revenue, and a visible credit if you offer it as an online service.

## If you need to create PDFs

These seven are mainly for reading. To make a PDF, look at [ReportLab](https://docs.reportlab.com/) (we used it for our test files), [fpdf2](https://github.com/py-pdf/fpdf2) for simple documents, or [WeasyPrint](https://github.com/Kozea/WeasyPrint) to turn HTML and CSS into pages. We haven't compared them.

## Test your own files first

1. Pick five real PDFs: a normal one, the ugliest table, a scan, a filled form and a file that mixes typed and scanned pages.
2. Write down three values from each that must appear in the output, including one from the last page.
3. Run two candidates and search for those values.
4. Count the pages that returned no text, and decide what your program does with them.
5. Read the license before you write more code.

## Limits of this comparison

We used a few short files in English, Python 3.13 on Linux, and default settings. We didn't test Windows, right-to-left text, equations, handwriting or damaged files, and we didn't measure text accuracy on a large set. The [py-pdf benchmarks](https://github.com/py-pdf/benchmarks) compare extraction across more documents, though they're run by the people behind pypdf.

For more options, see the PDF and document sections of the [Awesome Python list](/lists/awesome-python/), or [Awesome OCR](/lists/awesome-ocr/) if most of your files are scans. Building a command around your parser? We also [tested five Python CLI libraries](/blog/python-cli-library-comparison/).
