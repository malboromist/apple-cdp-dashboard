import pandas as pd
from pathlib import Path

# ==========================================================
# PATHS
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

QUESTION_FILE = PROJECT_ROOT / "data" / "processed" / "question_dictionary.csv"
RESPONSE_FILE = PROJECT_ROOT / "data" / "processed" / "master_responses.csv"

OUTPUT_FILE = PROJECT_ROOT / "data" / "processed" / "carbon_pricing.csv"

# ==========================================================
# LOAD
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

carbon = responses.merge(
    questions,
    on=["Year", "Question_ID"],
    how="left",
    suffixes=("_response", "")
)

carbon = carbon.loc[:, ~carbon.columns.duplicated()]

# ==========================================================
# FILTER SECTION
# ==========================================================

carbon = carbon[
    carbon["Section"] == "carbon pricing"
].copy()

# ==========================================================
# REMOVE DUPLICATES
# ==========================================================

carbon = carbon.drop_duplicates(
    subset=["Year", "Question_ID"]
)

# ==========================================================
# THEME
# ==========================================================

carbon["Theme"] = "Carbon Pricing"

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

carbon = carbon[
    [c for c in desired if c in carbon.columns]
]

# ==========================================================
# SORT
# ==========================================================

carbon = carbon.sort_values(
    ["Year", "Question_ID"]
).reset_index(drop=True)

# ==========================================================
# SAVE
# ==========================================================

carbon.to_csv(
    OUTPUT_FILE,
    index=False
)

print("=" * 60)
print("Carbon Pricing Dataset Created")
print("=" * 60)

print()

print(carbon.groupby("Year").size())

print()

print("Total Rows :", len(carbon))

print()

print("Saved to:")

print(OUTPUT_FILE)