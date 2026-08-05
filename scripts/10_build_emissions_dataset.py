import pandas as pd
from pathlib import Path

# ==========================================================
# PATHS
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

QUESTION_FILE = PROJECT_ROOT / "data" / "processed" / "question_dictionary.csv"
RESPONSE_FILE = PROJECT_ROOT / "data" / "processed" / "master_responses.csv"

OUTPUT_FILE = PROJECT_ROOT / "data" / "processed" / "emissions.csv"

# ==========================================================
# LOAD DATA
# ==========================================================

questions = pd.read_csv(QUESTION_FILE)
responses = pd.read_csv(RESPONSE_FILE)

# ==========================================================
# KEEP REQUIRED COLUMNS FROM QUESTION DICTIONARY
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

emissions = responses.merge(
    questions,
    on=["Year", "Question_ID"],
    how="left",
    suffixes=("_response", "")
)

# ==========================================================
# REMOVE DUPLICATE COLUMNS
# ==========================================================

emissions = emissions.loc[:, ~emissions.columns.duplicated()]

# ==========================================================
# FILTER EMISSION SECTIONS
# ==========================================================

emission_sections = [

    "emissions"

    

]

emissions = emissions[
    emissions["Section"].isin(emission_sections)
].copy()

# ==========================================================
# REMOVE DUPLICATES
# ==========================================================

emissions = emissions.drop_duplicates(
    subset=["Year", "Question_ID"]
)

# ==========================================================
# ADD THEME
# ==========================================================

emissions["Theme"] = "Emissions"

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

emissions = emissions[
    [c for c in desired if c in emissions.columns]
]

# ==========================================================
# SORT
# ==========================================================

emissions = emissions.sort_values(
    ["Year", "Section", "Question_ID"]
).reset_index(drop=True)

# ==========================================================
# SAVE
# ==========================================================

emissions.to_csv(
    OUTPUT_FILE,
    index=False
)

# ==========================================================
# SUMMARY
# ==========================================================

print("=" * 60)
print("Emissions Dataset Created")
print("=" * 60)

print()

print("Rows per Year")
print(emissions.groupby("Year").size())

print()

print("Rows per Section")
print(emissions.groupby("Section").size())

print()

print("Total Rows :", len(emissions))

print()

print("Saved to:")
print(OUTPUT_FILE)