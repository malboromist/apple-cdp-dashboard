import pandas as pd
from pathlib import Path

# ==========================================================
# PATHS
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

QUESTION_FILE = PROJECT_ROOT / "data" / "processed" / "question_dictionary.csv"
RESPONSE_FILE = PROJECT_ROOT / "data" / "processed" / "master_responses.csv"

OUTPUT_FILE = PROJECT_ROOT / "data" / "processed" / "risks.csv"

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

merged = responses.merge(
    questions,
    on=["Year", "Question_ID"],
    how="left",
    suffixes=("_response", "")
)

# ==========================================================
# FILTER RISK SECTIONS
# ==========================================================

risk_sections = [
    "risk"
]

risk = merged[
    merged["Section"].isin(risk_sections)
].copy()

# ==========================================================
# REMOVE DUPLICATES
# ==========================================================

risk = risk.drop_duplicates(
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

risk = risk[[c for c in desired if c in risk.columns]]

# ==========================================================
# SORT
# ==========================================================

risk = risk.sort_values(
    ["Year", "Question_ID"]
).reset_index(drop=True)

# ==========================================================
# SAVE
# ==========================================================

risk.to_csv(
    OUTPUT_FILE,
    index=False
)

# ==========================================================
# SUMMARY
# ==========================================================

print("=" * 60)
print("Risk Dataset Created")
print("=" * 60)

print()
print("Rows :", len(risk))
print()
print(risk.groupby("Year").size())
print()
print("Saved to:")
print(OUTPUT_FILE)