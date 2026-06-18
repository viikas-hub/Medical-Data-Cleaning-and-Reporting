import os
import pandas as pd


def clean_medical_data(input_file, output_file):
    print(" Starting Medical Data Cleaning Automation...")

    # 1. 'Raw_Dirty_Data' शीट लोड करें
    if not os.path.exists(input_file):
        print(f" Error: {input_file} not found!")
        return

    df = pd.read_excel(input_file, sheet_name="Raw_Dirty_Data")
    initial_rows = len(df)

    # 2. Duplicate rows हटाएं (यदि कोई हों)
    df.drop_duplicates(inplace=True)
    print(f"✔️ Removed {initial_rows - len(df)} duplicate rows.")

    # 3. Gender कॉलम को स्टैंडर्डाइज़ करें (M/f/MALE -> Male/Female)
    # पहले सारे स्पेस हटाएं और लोअरकेस करें
    df["Gender"] = df["Gender"].astype(str).str.strip().str.lower()
    gender_map = {
        "m": "Male",
        "male": "Male",
        "f": "Female",
        "female": "Female",
    }
    df["Gender"] = df["Gender"].map(gender_map).fillna("Unknown")
    print("✔️ Standardized 'Gender' column values.")

    # 4. Age कॉलम को ठीक करें (नकारात्मक उम्र को सकारात्मक में बदलें)
    df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
    df["Age"] = df["Age"].abs()  # -10 को 10 कर देगा
    df["Age"].fillna(df["Age"].median(), inplace=True)  # बची हुई खाली जगह पर मीडियन एज
    print("✔️ Fixed negative and missing values in 'Age'.")

    # 5. Missing Names और Blood Type को संभालें
    df["Name"].fillna("Unknown Patient", inplace=True)
    df["Blood_Type"].fillna("Not Tested", inplace=True)
    print("✔️ Handled missing values in 'Name' and 'Blood_Type'.")

    # 6. Treatment_Cost को सही नंबर फॉर्मेट में बदलें
    df["Treatment_Cost"] = pd.to_numeric(
        df["Treatment_Cost"], errors="coerce"
    ).fillna(0)

    # 7. क्लीन डेटा को नई एक्सेल फाइल में एक्सपोर्ट करें
    df.to_excel(output_file, index=False)
    print(
        f"🎉 Success! Cleaned data pipeline complete. Saved as: {output_file}\n"
    )


if __name__ == "__main__":
    INPUT_FILE = "Patient_Disease_10K_Dataset.xlsx"
    OUTPUT_FILE = "Cleaned_Patient_Data.xlsx"
    clean_medical_data(INPUT_FILE, OUTPUT_FILE)