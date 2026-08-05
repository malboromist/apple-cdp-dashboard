import re
import pandas as pd
from pathlib import Path

# ---------------------------------------------------
# PATHS
# ---------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FOLDER = PROJECT_ROOT / "data" / "interim"

OUTPUT_FOLDER = PROJECT_ROOT / "data" / "processed"

OUTPUT_FOLDER.mkdir(exist_ok=True, parents=True)

# ---------------------------------------------------
# REGEX
# ---------------------------------------------------

QUESTION_ID = re.compile(r"^C\d+(?:\.\d+)+(?:[a-z])?$")

SECTION = re.compile(r"^C\d+\.\s+(.+)$")

PAGE = re.compile(r"^PAGE\s+(\d+)$")

# ---------------------------------------------------
# YEARS
# ---------------------------------------------------

YEARS = ["2019","2020","2021","2022","2023"]

records = []

# ---------------------------------------------------
# PARSE
# ---------------------------------------------------

for year in YEARS:

    file = INPUT_FOLDER / f"{year}.txt"

    if not file.exists():

        print(f"{year}.txt missing")

        continue

    print(f"Processing {year}")

    with open(file,"r",encoding="utf8") as f:

        lines = [x.strip() for x in f.readlines()]

    page = None

    section = None

    i = 0

    while i < len(lines):

        line = lines[i]

        # ---------------- PAGE ----------------

        m = PAGE.match(line)

        if m:

            page = int(m.group(1))

            i += 1

            continue

        # ---------------- SECTION -------------

        s = SECTION.match(line)

        if s:

            section = s.group(1)

            i += 1

            continue

        # ---------------- QUESTION ------------

        if QUESTION_ID.match(line):

            qid = line

            question = ""

            j = i + 1

            while j < len(lines):

                nxt = lines[j]

                if nxt.startswith(f"({qid})"):

                    question = nxt.replace(f"({qid})","").strip()

                    break

                j += 1

            records.append({

                "Year":year,

                "Page":page,

                "Section":section,

                "Question_ID":qid,

                "Question":question

            })

        i += 1

# ---------------------------------------------------
# SAVE
# ---------------------------------------------------

df = pd.DataFrame(records)

df = df.sort_values(

    ["Year","Page","Question_ID"]

).reset_index(drop=True)

outfile = OUTPUT_FOLDER / "old_question_inventory.csv"

df.to_csv(outfile,index=False)

print()

print(df.head(20))

print()

print(df.groupby("Year").size())

print()

print(outfile)