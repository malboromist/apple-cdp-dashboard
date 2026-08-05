import re
import pandas as pd
from pathlib import Path

# ==========================================================
# PATHS
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

TEXT_FOLDER = PROJECT_ROOT / "data" / "interim"

DATA_FOLDER = PROJECT_ROOT / "data" / "processed"

OUTPUT_FOLDER = PROJECT_ROOT / "data" / "processed"

QUESTION_FILE = DATA_FOLDER / "question_dictionary.csv"

# ==========================================================
# LOAD QUESTION DICTIONARY
# ==========================================================

questions = pd.read_csv(QUESTION_FILE)

questions["Question_ID"] = questions["Question_ID"].astype(str)
questions["Year"] = questions["Year"].astype(int)

print(f"\nLoaded {len(questions)} questions")

# ==========================================================
# READ ALL TEXT FILES
# ==========================================================

text_cache = {}

for txt in TEXT_FOLDER.glob("*.txt"):

    year_match = re.search(r"20\d{2}", txt.stem)

    if not year_match:
        continue

    year = int(year_match.group())

    with open(txt, encoding="utf8") as f:

        lines = [x.rstrip() for x in f.readlines()]

    text_cache[year] = lines

print(f"Loaded {len(text_cache)} text files")

# ==========================================================
# PAGE LOOKUP
# ==========================================================

page_lookup = {}

page_pattern = re.compile(r"^PAGE\s+(\d+)$")

for year, lines in text_cache.items():

    pages = {}

    current_page = None

    for idx, line in enumerate(lines):

        m = page_pattern.match(line.strip())

        if m:

            current_page = int(m.group(1))

        pages[idx] = current_page

    page_lookup[year] = pages

# ==========================================================
# QUESTION LOCATION
# ==========================================================

question_locations = {}

for year, lines in text_cache.items():

    location = {}

    for idx, line in enumerate(lines):

        line_clean = line.strip()

        if line_clean == "":
            continue

        # OLD FORMAT

        m = re.match(r"^\((C[\d\.a-z]+)\)", line_clean)

        if m:

            location[m.group(1)] = idx

            continue

        # NEW FORMAT

        m = re.match(r"^\(([\d\.]+)\)", line_clean)

        if m:

            location[m.group(1)] = idx

            continue

    question_locations[year] = location

print("Question index created.")

# ==========================================================
# HELPER FUNCTION
# ==========================================================

def get_line(year, qid):

    return question_locations.get(year, {}).get(qid, None)

print("Framework ready.")

# ==========================================================
# EXTRACT RESPONSES
# ==========================================================

records = []

print("\nExtracting responses...\n")

for year in sorted(questions["Year"].unique()):

    print(f"Year {year}")

    lines = text_cache[year]

    year_questions = (
        questions[questions["Year"] == year]
        .copy()
        .reset_index(drop=True)
    )

    # ------------------------------------------------------
    # Find start line for every question
    # ------------------------------------------------------

    year_questions["Start_Line"] = year_questions["Question_ID"].apply(
        lambda x: get_line(year, str(x))
    )

    # Remove IDs that were never found
    year_questions = year_questions.dropna(subset=["Start_Line"])

    year_questions["Start_Line"] = year_questions["Start_Line"].astype(int)

    year_questions = year_questions.sort_values("Start_Line").reset_index(drop=True)

    # ------------------------------------------------------
    # Extract responses
    # ------------------------------------------------------

    for i in range(len(year_questions)):

        current = year_questions.iloc[i]

        start = current["Start_Line"]

        if i == len(year_questions) - 1:
            end = len(lines)
        else:
            end = year_questions.iloc[i + 1]["Start_Line"]

        # ----------------------------------------------

        response_lines = lines[start + 1:end]

        response = "\n".join(response_lines).strip()

        # ----------------------------------------------

        word_count = len(response.split())

        char_count = len(response)

        has_numeric = bool(re.search(r"\d", response))

        has_table = (
            "Select from:" in response
            or "Row" in response
            or "[Fixed row]" in response
            or "[Add row]" in response
        )

        page_start = page_lookup[year].get(start)

        page_end = page_lookup[year].get(end - 1)

        records.append({

            "Year": year,

            "Questionnaire": current["Questionnaire"],

            "Question_ID": current["Question_ID"],

            "Question": current["Question"],

            "Section": current["Section"],

            "Level": current["Level"],

            "Page_Start": page_start,

            "Page_End": page_end,

            "Word_Count": word_count,

            "Character_Count": char_count,

            "Has_Numeric": has_numeric,

            "Has_Table": has_table,

            "Response": response

        })

print("\nResponse extraction finished.")

# ==========================================================
# SAVE
# ==========================================================

master = pd.DataFrame(records)

master = master.sort_values(
    ["Year", "Page_Start", "Question_ID"]
).reset_index(drop=True)

outfile = OUTPUT_FOLDER / "master_responses.csv"

master.to_csv(outfile, index=False)

print("\n====================================")
print("MASTER RESPONSE DATASET CREATED")
print("====================================\n")

print(master.groupby("Year").size())

print("\nTotal Responses:", len(master))

print("\nSaved to:")

print(outfile)

print("\nPreview:\n")

print(master.head(10))