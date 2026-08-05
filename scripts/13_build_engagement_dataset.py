import pandas as pd
from pathlib import Path

# ==========================================================
# PATHS
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

QUESTION_FILE = PROJECT_ROOT / "data" / "processed" / "question_dictionary.csv"
RESPONSE_FILE = PROJECT_ROOT / "data" / "processed" / "master_responses.csv"

OUTPUT_FILE = PROJECT_ROOT / "data" / "processed" / "engagement.csv"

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

engagement = responses.merge(
    questions,
    on=["Year", "Question_ID"],
    how="left",
    suffixes=("_response", "")
)

# ==========================================================
# REMOVE DUPLICATE COLUMNS
# ==========================================================

engagement = engagement.loc[:, ~engagement.columns.duplicated()]

# ==========================================================
# FILTER SECTION
# ==========================================================

engagement_sections = [
    "engagement"
]

engagement = engagement[
    engagement["Section"].isin(engagement_sections)
].copy()

# ==========================================================
# REMOVE DUPLICATES
# ==========================================================

engagement = engagement.drop_duplicates(
    subset=["Year", "Question_ID"]
)

# ==========================================================
# ADD THEME
# ==========================================================

engagement["Theme"] = "Engagement"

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

engagement = engagement[
    [c for c in desired if c in engagement.columns]
]

# ==========================================================
# SORT
# ==========================================================

engagement = engagement.sort_values(
    ["Year", "Question_ID"]
).reset_index(drop=True)

# ==========================================================
# SAVE
# ==========================================================

engagement.to_csv(
    OUTPUT_FILE,
    index=False
)

# ==========================================================
# SUMMARY
# ==========================================================

print("=" * 60)
print("Engagement Dataset Created")
print("=" * 60)

print()

print("Rows per Year")
print(engagement.groupby("Year").size())

print()

print("Total Rows :", len(engagement))

print()

print("Saved to:")
print(OUTPUT_FILE)