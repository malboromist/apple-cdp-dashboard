import pandas as pd
from pathlib import Path

# -------------------------------------------------
# PATHS
# -------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT = PROJECT_ROOT / "data" / "processed"
OUTPUT = PROJECT_ROOT / "data" / "processed"

# -------------------------------------------------
# READ
# -------------------------------------------------

old_df = pd.read_csv(INPUT / "old_question_inventory.csv")
new_df = pd.read_csv(INPUT / "new_question_inventory.csv")

# -------------------------------------------------
# STANDARDIZE
# -------------------------------------------------

# Add Questionnaire column to old data
old_df["Questionnaire"] = "Climate"

# Ensure Level exists
if "Level" not in old_df.columns:
    old_df["Level"] = old_df["Question_ID"].astype(str).str.count(r"\.") + 1

# Reorder columns
columns = [
    "Year",
    "Questionnaire",
    "Page",
    "Section",
    "Question_ID",
    "Level",
    "Question"
]

old_df = old_df[columns]
new_df = new_df[columns]

# -------------------------------------------------
# MERGE
# -------------------------------------------------

master = pd.concat([old_df, new_df], ignore_index=True)

master = (
    master
    .drop_duplicates(subset=["Year", "Question_ID"])
    .sort_values(["Year", "Page", "Question_ID"])
    .reset_index(drop=True)
)

# -------------------------------------------------
# SAVE
# -------------------------------------------------

outfile = OUTPUT / "question_dictionary.csv"

master.to_csv(outfile, index=False)

print("\nQuestion Dictionary Created\n")
print(master.groupby("Year").size())
print("\nTotal Questions:", len(master))
print("\nSaved to:", outfile)