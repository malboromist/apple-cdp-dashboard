import re
import pandas as pd
from pathlib import Path

# -------------------------------------------------
# PATHS
# -------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FOLDER = PROJECT_ROOT / "data" / "interim"
OUTPUT_FOLDER = PROJECT_ROOT / "data" / "processed"

OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

# -------------------------------------------------
# REGEX
# -------------------------------------------------

PAGE_PATTERN = re.compile(r"^PAGE\s+(\d+)$")

SECTION_PATTERN = re.compile(r"^C\d+\.\s+(.+)$")

# Matches:
# (1.1)
# (1.24)
# (2.2.7)
# (4.10.3)
QUESTION_PATTERN = re.compile(r"^\((\d+(?:\.\d+){1,2})\)\s*(.*)$")

records = []

# -------------------------------------------------
# READ FILES
# -------------------------------------------------

for file in sorted(INPUT_FOLDER.glob("*.txt")):

    year_match = re.search(r"20\d{2}", file.stem)

    if not year_match:
        continue

    year = int(year_match.group())

    if year < 2024:
        continue

    print(f"\nProcessing {file.name}")

    with open(file, "r", encoding="utf8") as f:
        lines = [line.strip() for line in f]

    current_page = None
    current_section = None

    for line in lines:

        if line == "":
            continue

        # -----------------------------
        # PAGE
        # -----------------------------

        m = PAGE_PATTERN.match(line)

        if m:
            current_page = int(m.group(1))
            continue

        # -----------------------------
        # SECTION
        # -----------------------------

        m = SECTION_PATTERN.match(line)

        if m:
            current_section = m.group(1)
            continue

        # -----------------------------
        # QUESTION
        # -----------------------------

        m = QUESTION_PATTERN.match(line)

        if not m:
            continue

        qid = m.group(1)
        question = m.group(2).strip()

        # Ignore IDs with FOUR OR MORE LEVELS
        # Example:
        # 4.1.2.1
        # 2.2.2.14

        if qid.count(".") >= 3:
            continue

        # Ignore empty question text
        if question == "":
            continue

        records.append({

            "Year": year,

            "Questionnaire": "Corporate",

            "Page": current_page,

            "Section": current_section,

            "Question_ID": qid,

            "Level": qid.count(".") + 1,

            "Question": question

        })

# -------------------------------------------------
# SAVE
# -------------------------------------------------

df = pd.DataFrame(records)

df = df.drop_duplicates()

df = df.sort_values(
    ["Year", "Page", "Question_ID"]
).reset_index(drop=True)

outfile = OUTPUT_FOLDER / "new_question_inventory.csv"

df.to_csv(outfile, index=False)

print("\nQuestions extracted:", len(df))
print(df.groupby("Year").size())
print("\nSaved:", outfile)