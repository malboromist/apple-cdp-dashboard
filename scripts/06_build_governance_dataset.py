import pandas as pd
from pathlib import Path

# ==========================================================
# PATHS
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

QUESTION_FILE = PROJECT_ROOT / "data" / "processed" / "question_dictionary.csv"
RESPONSE_FILE = PROJECT_ROOT / "data" / "processed" / "master_responses.csv"

OUTPUT_FILE = PROJECT_ROOT / "data" / "processed" / "governance.csv"

# ==========================================================
# LOAD DATA
# ==========================================================

questions = pd.read_csv(QUESTION_FILE)
responses = pd.read_csv(RESPONSE_FILE)

# ==========================================================
# KEEP ONLY REQUIRED COLUMNS FROM QUESTION DICTIONARY
# ==========================================================

questions = questions[
    [
        "Year",
        "Question_ID",
        "Questionnaire",
        "Section",
        "Page",
        "Level",
        "Question",
    ]
]

# ==========================================================
# MERGE
# ==========================================================

gov = responses.merge(

    questions,

    on=["Year", "Question_ID"],

    how="left",

    suffixes=("_response", "")

)

# ==========================================================
# FILTER GOVERNANCE SECTION
# ==========================================================

gov = gov[
    gov["Section"] == "governance"
].copy()

# ==========================================================
# REMOVE DUPLICATES
# ==========================================================

gov = gov.drop_duplicates(
    subset=["Year", "Question_ID"]
)

# ==========================================================
# REORDER COLUMNS
# ==========================================================

desired = [

    "Year",

    "Questionnaire",

    "Section",

    "Page",

    "Question_ID",

    "Level",

    "Question",

    "Response",

    "Word_Count",

    "Character_Count",

    "Has_Numeric",

    "Has_Table"

]

gov = gov[[c for c in desired if c in gov.columns]]

# ==========================================================
# SORT
# ==========================================================

gov = gov.sort_values(

    ["Year", "Question_ID"]

).reset_index(drop=True)

# ==========================================================
# SAVE
# ==========================================================

gov.to_csv(

    OUTPUT_FILE,

    index=False

)

# ==========================================================
# SUMMARY
# ==========================================================

print("=" * 60)
print("Governance Dataset Created")
print("=" * 60)

print()

print("Rows :", len(gov))

print()

print(gov.groupby("Year").size())

print()

print("Saved to:")

print(OUTPUT_FILE)