import pandas as pd
from pathlib import Path

# ==========================================================
# PATHS
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

QUESTION_FILE = PROJECT_ROOT / "data" / "processed" / "question_dictionary.csv"
RESPONSE_FILE = PROJECT_ROOT / "data" / "processed" / "master_responses.csv"

OUTPUT_FILE = PROJECT_ROOT / "data" / "processed" / "additional_metrics.csv"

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

additional = responses.merge(
    questions,
    on=["Year", "Question_ID"],
    how="left",
    suffixes=("_response", "")
)

# Remove duplicate columns
additional = additional.loc[:, ~additional.columns.duplicated()]

# ==========================================================
# FILTER SECTION
# ==========================================================

additional_sections = [
    "additional metrics"
]

additional = additional[
    additional["Section"].isin(additional_sections)
].copy()

# ==========================================================
# REMOVE DUPLICATES
# ==========================================================

additional = additional.drop_duplicates(
    subset=["Year", "Question_ID"]
)

# ==========================================================
# ADD THEME
# ==========================================================

additional["Theme"] = "Additional Metrics"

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

additional = additional[
    [c for c in desired if c in additional.columns]
]

# ==========================================================
# SORT
# ==========================================================

additional = additional.sort_values(
    ["Year", "Question_ID"]
).reset_index(drop=True)

# ==========================================================
# SAVE
# ==========================================================

additional.to_csv(
    OUTPUT_FILE,
    index=False
)

# ==========================================================
# SUMMARY
# ==========================================================

print("=" * 60)
print("Additional Metrics Dataset Created")
print("=" * 60)

print()

print("Rows per Year")
print(additional.groupby("Year").size())

print()

print("Total Rows :", len(additional))

print()

print("Saved to:")
print(OUTPUT_FILE)