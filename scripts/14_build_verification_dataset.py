import pandas as pd
from pathlib import Path

# ==========================================================
# PATHS
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

QUESTION_FILE = PROJECT_ROOT / "data" / "processed" / "question_dictionary.csv"
RESPONSE_FILE = PROJECT_ROOT / "data" / "processed" / "master_responses.csv"

OUTPUT_FILE = PROJECT_ROOT / "data" / "processed" / "verification.csv"

# ==========================================================
# LOAD DATA
# ==========================================================

questions = pd.read_csv(QUESTION_FILE)
responses = pd.read_csv(RESPONSE_FILE)

# ==========================================================
# KEEP REQUIRED COLUMNS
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

verification = responses.merge(
    questions,
    on=["Year", "Question_ID"],
    how="left",
    suffixes=("_response", "")
)

verification = verification.loc[:, ~verification.columns.duplicated()]

# ==========================================================
# FILTER SECTION
# ==========================================================

verification_sections = [
    "verification"
]

verification = verification[
    verification["Section"].isin(verification_sections)
].copy()

# ==========================================================
# REMOVE DUPLICATES
# ==========================================================

verification = verification.drop_duplicates(
    subset=["Year", "Question_ID"]
)

# ==========================================================
# ADD THEME
# ==========================================================

verification["Theme"] = "Verification"

# ==========================================================
# REORDER COLUMNS
# ==========================================================

desired = [

    "Theme",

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

verification = verification[
    [c for c in desired if c in verification.columns]
]

# ==========================================================
# SORT
# ==========================================================

verification = verification.sort_values(
    ["Year", "Question_ID"]
).reset_index(drop=True)

# ==========================================================
# SAVE
# ==========================================================

verification.to_csv(
    OUTPUT_FILE,
    index=False
)

# ==========================================================
# SUMMARY
# ==========================================================

print("=" * 60)
print("Verification Dataset Created")
print("=" * 60)

print()

print("Rows per Year")
print(verification.groupby("Year").size())

print()

print("Total Rows :", len(verification))

print()

print("Saved to:")
print(OUTPUT_FILE)