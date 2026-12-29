import pandas as pd

inputFile = "unsortedInventory.xlsx"
outputFile = "sortedInventory.xlsx"

# Load export
df = pd.read_excel(inputFile)

# Desired column order
columns = [
    "Status",
    "Category",
    "Master Category",
    "Room",
    "Product",
    "Package ID",
    "Available"
]

# Keep only these columns and reorder them
df = df[columns]

# Sort master category and product columns
df = df.sort_values(
    by=['Master Category', "Product"],
    key=lambda col: col.str.lower(),
)

# Save
df.to_excel(outputFile, index=False)

print("Done!")