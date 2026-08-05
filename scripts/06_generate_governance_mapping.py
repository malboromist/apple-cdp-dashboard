import pandas as pd
from pathlib import Path

# ---------------------------------------------------
# PATHS
# ---------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT = PROJECT_ROOT / "data" / "processed" / "question_dictionary.csv"

OUTPUT = PROJECT_ROOT / "data" / "processed"

# ---------------------------------------------------
# LOAD
# ---------------------------------------------------

df = pd.read_csv(INPUT)

# ---------------------------------------------------
# GOVERNANCE KEYWORDS
# ---------------------------------------------------

keywords = [
    "board",
    "govern",
    "management",
    "committee",
    "incentive",
    "policy",
    "collaborative",
    "transparency",
    "environmental policy",
    "published information",
    "competency"
]

pattern = "|".join(keywords)

gov = df[
    df["Question"].str.contains(pattern, case=False, na=False)
].copy()

gov = gov.sort_values(["Year", "Question_ID"])

# ---------------------------------------------------
# SAVE
# ---------------------------------------------------

gov.to_csv(
    OUTPUT / "governance_mapping_candidate.csv",
    index=False
)

print(gov[["Year", "Question_ID", "Question"]])

print("\nRows:", len(gov))