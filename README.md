# PDF Term Search

A lightweight command-line tool that recursively scans a directory for PDF files and searches for one or more terms across both file contents and file names. Built to help quickly locate documents in large, unorganized folder structures (e.g. shared drives with hundreds of quality/compliance documents).

## Features

- **Recursive search** — scans the target directory and all subfolders automatically.
- **Multi-term search** — search for several terms in a single run (comma-separated).
- **Fuzzy-friendly matching** — strips spaces and normalizes case before comparing, so `"quality report"` matches `"QualityReport"`, `"Quality  Report"`, etc.
- **Searches both content and filename** — a term matches if it's found inside the PDF text *or* in the file name itself.
- **Progress bar** — shows an estimated live progress percentage while processing, since large folders with many/large PDFs can take a while.
- **Fault-tolerant** — if a specific PDF is corrupted or unreadable, it's skipped instead of crashing the whole run.

## Requirements

- Python 3.8+
- [pypdf](https://pypi.org/project/pypdf/)

## Installation

```bash
git clone https: (https://github.com/caiovrsdev/pdf-term-search)
cd pdf-term-search
python -m pip install pypdf
```

## Usage

1. Open `pdf_search.py` and set the `path` variable to the folder you want to search:

```python
path = r"F:\YOUR_FOLDER_HERE"
```

2. Run the script:

```bash
python pdf_search.py
```

3. When prompted, type the term(s) you're looking for, separated by commas:

```
What are you searching for? (comma-separated): invoice, contract 2024, safety report
```

4. The tool will scan every PDF found and print out matches per term:

```
[Term: invoice]
  -> invoice_march.pdf
  -> old_invoice_backup.pdf

[Term: contract 2024]
  No matching document found.
```

## How it works

1. Recursively lists every `.pdf` file under the target directory using `pathlib.Path.rglob`.
2. For each file, extracts all text using `pypdf`.
3. Normalizes both the extracted text and the file name (lowercase, no spaces) to reduce false negatives caused by formatting differences.
4. Checks whether each search term appears in the normalized text or file name.
5. Prints a summary grouped by search term.
<img width="1217" height="164" alt="image" src="https://github.com/user-attachments/assets/2cfdf620-86f3-45bd-8a71-c2e0b15f2605" />


## Known limitations

- Text extraction relies on the PDF having a text layer — scanned/image-only PDFs won't be searchable unless OCR'd beforehand.
- Progress percentage is an estimate based on file count, not file size or page count, so it may move unevenly on folders with mixed small/large files.
- Matching is exact-substring based (after normalization) — no fuzzy/typo-tolerant search.

## Possible future improvements

- OCR fallback for scanned PDFs (e.g. via `pytesseract`).
- Export results to a `.csv` or `.xlsx` file.
- Parallel processing for faster scans on large folders.
- Optional GUI (e.g. with `tkinter`) for non-technical users.

## License

MIT
