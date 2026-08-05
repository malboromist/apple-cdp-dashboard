import pandas as pd
from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill

# -------------------------------------------------------
# PATHS
# -------------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT = PROJECT_ROOT / "data" / "processed" / "question_dictionary.csv"

OUTPUT = PROJECT_ROOT / "data" / "processed" / "question_mapping.xlsx"

# -------------------------------------------------------
# LOAD DATA
# -------------------------------------------------------

df = pd.read_csv(INPUT)

# Sort nicely
df = df.sort_values(
    ["Year", "Section", "Question_ID"]
).reset_index(drop=True)

# -------------------------------------------------------
# CREATE WORKBOOK
# -------------------------------------------------------

wb = Workbook()
ws = wb.active
ws.title = "Question Mapping"

headers = [
    "Dashboard_Page",
    "Theme",
    "Dashboard_Variable",
    "Variable_ID",
    "Year",
    "Questionnaire",
    "Section",
    "Question_ID",
    "Question",
    "Level",
    "Page",
    "Data_Type",
    "Output_Type",
    "Extraction_Rule",
    "Notes"
]

for col, header in enumerate(headers, start=1):

    cell = ws.cell(row=1, column=col)

    cell.value = header

    cell.font = Font(bold=True)

    cell.fill = PatternFill(
        fill_type="solid",
        fgColor="D9EAD3"
    )

# -------------------------------------------------------
# WRITE DATA
# -------------------------------------------------------

row = 2

for _, r in df.iterrows():

    ws.cell(row=row, column=5).value = r["Year"]
    ws.cell(row=row, column=6).value = r["Questionnaire"]
    ws.cell(row=row, column=7).value = r["Section"]
    ws.cell(row=row, column=8).value = r["Question_ID"]
    ws.cell(row=row, column=9).value = r["Question"]
    ws.cell(row=row, column=10).value = r["Level"]
    ws.cell(row=row, column=11).value = r["Page"]

    row += 1

# -------------------------------------------------------
# AUTO WIDTH
# -------------------------------------------------------

for column in ws.columns:

    length = max(len(str(cell.value)) if cell.value else 0 for cell in column)

    ws.column_dimensions[column[0].column_letter].width = min(length + 3, 60)

# -------------------------------------------------------
# SAVE
# -------------------------------------------------------

wb.save(OUTPUT)

print("\nWorkbook Created Successfully!\n")

print(f"Rows written : {len(df)}")

print(f"Saved to : {OUTPUT}")