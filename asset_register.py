import csv

input_file = "practice-data.csv"
output_file = "Asset_Register.csv"

# Read practice data
with open(input_file, "r") as file:
    reader = csv.DictReader(file)
    records = list(reader)

# Find unique assets
assets = sorted(set(row["asset"].strip()
                    for row in records))

# Create Asset Register
with open(output_file, "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Asset ID", "Owner", "Source"])

    for asset in assets:
        writer.writerow([
            asset,
            "Not provided",
            input_file
        ])

print("Total records:", len(records))
print("Unique assets:", len(assets))
print("Asset Register created!")
