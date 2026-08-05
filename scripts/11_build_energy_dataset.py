import pandas as pd
from pathlib import Path

# ==========================================================
# PATHS
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

QUESTION_FILE = PROJECT_ROOT / "data" / "processed" / "question_dictionary.csv"
RESPONSE_FILE = PROJECT_ROOT / "data" / "processed" / "master_responses.csv"

OUTPUT_FILE = PROJECT_ROOT / "data" / "processed" / "energy.csv"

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

energy = responses.merge(
    questions,
    on=["Year", "Question_ID"],
    how="left",
    suffixes=("_response", "")
)

# ==========================================================
# REMOVE DUPLICATE COLUMNS
# ==========================================================

energy = energy.loc[:, ~energy.columns.duplicated()]

# ==========================================================
# FILTER ENERGY SECTION
# ==========================================================

energy = energy[
    energy["Section"].isin(["Energy", "energy"])
].copy()
# ==========================================================
# REMOVE DUPLICATES
# ==========================================================

energy = energy.drop_duplicates(
    subset=["Year", "Question_ID"]
)

# ==========================================================
# ADD THEME
# ==========================================================

energy["Theme"] = "Energy"

# ==========================================================
# REORDER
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

energy = energy[
    [c for c in desired if c in energy.columns]
]

# ==========================================================
# SORT
# ==========================================================

energy = energy.sort_values(
    ["Year", "Question_ID"]
).reset_index(drop=True)

# ==========================================================
# SAVE
# ==========================================================

energy.to_csv(
    OUTPUT_FILE,
    index=False
)

# ==========================================================
# SUMMARY
# ==========================================================

print("=" * 60)
print("Energy Dataset Created")
print("=" * 60)

print()

print(energy.groupby("Year").size())

print()

print("Total Rows :", len(energy))

print()

print("Saved to:")

print(OUTPUT_FILE)