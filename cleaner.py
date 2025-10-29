import os
import pandas as pd

# Input and output folders
input_folder = "test_files/before"
output_folder = "test_files/after"
os.makedirs(output_folder, exist_ok=True)

# Loop through all CSV files in the before folder
for filename in os.listdir(input_folder):
    if filename.endswith(".csv"):
        input_path = os.path.join(input_folder, filename)
        output_path = os.path.join(output_folder, filename)

        df = pd.read_csv(input_path)

        print(f"Cleaning: {filename}")
        print(f"Original rows: {len(df)}")

        # Remove duplicates
        df = df.drop_duplicates()

        # Strip whitespace
        df = df.apply(lambda x: x.str.strip() if x.dtype == "object" else x)

        # Clean headers
        df.columns = df.columns.str.strip().str.replace(' +', ' ', regex=True)

        # Save cleaned CSV
        df.to_csv(output_path, index=False)
        print(f"Cleaned rows: {len(df)} → Saved to: {output_path}\n")

print("✅ CSV cleaning complete!")
