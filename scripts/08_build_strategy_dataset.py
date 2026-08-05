import pandas as pd
from pathlib import Path

# ==========================================================
# PATHS
# ==========================================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent

QUESTION_FILE = PROJECT_ROOT / "data" / "processed" / "question_dictionary.csv"
RESPONSE_FILE = PROJECT_ROOT / "data" / "processed" / "master_responses.csv"

OUTPUT_FILE = PROJECT_ROOT / "data" / "processed" / "strategy.csv"

# ==========================================================
# LOAD
# ==========================================================

questions = pd.read_csv(QUESTION_FILE)
responses = pd.read_csv(RESPONSE_FILE)

# ==========================================================
# KEEP ONLY REQUIRED COLUMNS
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

strategy = responses.merge(

    questions,

    on=["Year", "Question_ID"],

    how="left",

    suffixes=("_response", "")

)

# ==========================================================
# FILTER STRATEGY
# ==========================================================

strategy_sections = [

    "strategy",

    

]

strategy = strategy[
    strategy["Section"].isin(strategy_sections)
].copy()

# ==========================================================
# REMOVE DUPLICATES
# ==========================================================

strategy = strategy.drop_duplicates(
    subset=["Year", "Question_ID"]
)

# ==========================================================
# ADD THEME
# ==========================================================

strategy["Theme"] = "Strategy"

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

strategy = strategy[[c for c in desired if c in strategy.columns]]

strategy = strategy.sort_values(

    ["Year", "Question_ID"]

).reset_index(drop=True)

# ==========================================================
# SAVE
# ==========================================================

strategy.to_csv(

    OUTPUT_FILE,

    index=False

)

# ==========================================================
# SUMMARY
# ==========================================================

print("="*60)
print("Strategy Dataset Created")
print("="*60)

print()

print(strategy.groupby("Year").size())

print()

print("Rows :", len(strategy))

print()

print("Saved to")

print(OUTPUT_FILE)