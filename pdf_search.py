from pathlib import Path
from pypdf import PdfReader
import sys


def search_in_pdfs(directory: str, terms: list[str]):
    root = Path(directory)
    if not root.is_dir():
        print("Error: the directory does not exist or is inaccessible.")
        return

    # Maps original term -> normalized term (no spaces, lowercase) for matching
    search_terms = {t: t.replace(" ", "").lower() for t in terms}
    results = {t: [] for t in terms}

    # List all PDFs first so we know the total (needed to estimate progress)
    print("Scanning for PDF files...")
    pdf_files = list(root.rglob("*.pdf"))
    total = len(pdf_files)

    if total == 0:
        print("No PDF files found in the directory.")
        return

    print(f"{total} file(s) found. Starting to read...\n")

    for i, pdf_file in enumerate(pdf_files, start=1):
        # Estimated progress bar (overwrites the same terminal line)
        percentage = (i / total) * 100
        filled_blocks = int(percentage // 5)  # 20-block bar
        bar = "█" * filled_blocks + "░" * (20 - filled_blocks)
        sys.stdout.write(f"\r[{bar}] {percentage:5.1f}%  ({i}/{total}) - {pdf_file.name[:40]:<40}")
        sys.stdout.flush()

        try:
            reader = PdfReader(pdf_file)
            text = "".join(page.extract_text() or "" for page in reader.pages)

            # Normalize extracted text and filename to avoid false negatives
            clean_text = text.replace(" ", "").replace("\n", "").lower()
            clean_name = pdf_file.name.replace(" ", "").lower()

            for original_term, normalized_term in search_terms.items():
                if normalized_term in clean_text or normalized_term in clean_name:
                    results[original_term].append(pdf_file.name)
        except Exception:
            continue

    # Finish the bar at 100% and move to a new line before printing results
    sys.stdout.write("\r" + " " * 100 + "\r")
    print(f"[{'█'*20}] 100.0%  ({total}/{total}) - Done!\n")

    for term, files in results.items():
        print(f"\n[Term: {term}]")
        print("\n".join(f"  -> {f}" for f in files) if files else "  No matching document found.")


if __name__ == "__main__":
    path = r"F:\YOUR_FOLDER_HERE"
    user_input = input("What are you searching for? (comma-separated): ")
    search_terms_input = [t.strip() for t in user_input.split(",") if t.strip()]

    if search_terms_input:
        search_in_pdfs(path, search_terms_input)
