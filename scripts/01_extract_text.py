import fitz  # PyMuPDF
from pathlib import Path
from tqdm import tqdm
import re

# --------------------------------------------------
# PATHS
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FOLDER = PROJECT_ROOT / "data" / "raw"
OUTPUT_FOLDER = PROJECT_ROOT / "data" / "interim"

OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# CLEANING FUNCTION
# --------------------------------------------------

def clean_text(text):

    # remove excessive spaces
    text = re.sub(r"[ \t]+", " ", text)

    # remove repeated blank lines
    text = re.sub(r"\n{3,}", "\n\n", text)

    # remove CDP footer/page text
    text = re.sub(r"CDP Page \d+ of \d+", "", text)

    # remove strange unicode spaces
    text = text.replace("\u00a0", " ")

    return text.strip()


# --------------------------------------------------
# PDF TO TEXT
# --------------------------------------------------

pdf_files = sorted(INPUT_FOLDER.glob("*.pdf"))

for pdf_path in tqdm(pdf_files):

    doc = fitz.open(pdf_path)

    pages = []

    for page_number, page in enumerate(doc, start=1):

        text = page.get_text("text")

        text = clean_text(text)

        pages.append(
            f"\n\n"
            f"{'='*80}\n"
            f"PAGE {page_number}\n"
            f"{'='*80}\n\n"
            f"{text}"
        )

    output_file = OUTPUT_FOLDER / (pdf_path.stem + ".txt")

    with open(output_file, "w", encoding="utf-8") as f:
        f.write("\n".join(pages))

print("\nDone!")