import re
import pandas as pd
from pathlib import Path

# --------------------------------------------------
# PATHS
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FOLDER = PROJECT_ROOT / "data" / "interim"

OUTPUT_FOLDER = PROJECT_ROOT / "data" / "processed"

OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

# --------------------------------------------------
# REGEX
# --------------------------------------------------

# Old CDP IDs
OLD_ID = re.compile(r"^C\d+(?:\.\d+)+(?:[a-z])?$")

# New Corporate IDs
NEW_ID = re.compile(r"^\(\d+(?:\.\d+)+\)$")

# Section headings
SECTION = re.compile(r"^C\d+\.\s+(.+)$")

# Page
PAGE = re.compile(r"^PAGE\s+(\d+)$")

# --------------------------------------------------
# PROCESS FILES
# --------------------------------------------------

records = []

for txt_file in sorted(INPUT_FOLDER.glob("*.txt")):

    year = re.search(r"(20\d{2})", txt_file.stem).group(1)

    print(f"Processing {year}")

    with open(txt_file, encoding="utf8") as f:
        lines = [x.strip() for x in f.readlines()]

    current_page = None
    current_section = None

    i = 0

    while i < len(lines):

        line = lines[i]

        # -------------------------------
        # PAGE
        # -------------------------------

        page_match = PAGE.match(line)

        if page_match:

            current_page = int(page_match.group(1))

            i += 1

            continue

        # -------------------------------
        # SECTION
        # -------------------------------

        sec = SECTION.match(line)

        if sec:

            current_section = sec.group(1)

            i += 1

            continue

        # -------------------------------
        # OLD FORMAT
        # Example
        #
        # C1.1
        # (C1.1) Is there...
        # -------------------------------

        if OLD_ID.match(line):

            qid = line

            question = ""

            if i + 1 < len(lines):

                nxt = lines[i + 1]

                prefix = f"({qid})"

                if nxt.startswith(prefix):

                    question = nxt.replace(prefix, "").strip()

            records.append({

                "Year": year,

                "Page": current_page,

                "Section": current_section,

                "Question_ID": qid,

                "Question": question

            })

            i += 1

            continue

        # -------------------------------
        # NEW FORMAT
        #
        # (4.1.1)
        # Question...
        # -------------------------------

        if NEW_ID.match(line):

            qid = line.replace("(", "").replace(")", "")

            question = ""

            if i + 1 < len(lines):

                question = lines[i + 1].strip()

            records.append({

                "Year": year,

                "Page": current_page,

                "Section": current_section,

                "Question_ID": qid,

                "Question": question

            })

            i += 1

            continue

        i += 1

# --------------------------------------------------
# SAVE
# --------------------------------------------------

df = pd.DataFrame(records)

df = df.sort_values(

    ["Year", "Page", "Question_ID"]

).reset_index(drop=True)

outfile = OUTPUT_FOLDER / "question_inventory.csv"

df.to_csv(outfile, index=False)

print()

print(df.head(20))

print()

print(f"Questions extracted : {len(df)}")

print(f"Saved to : {outfile}")