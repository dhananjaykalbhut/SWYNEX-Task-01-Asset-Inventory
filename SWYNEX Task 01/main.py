import pandas as pd
import os

print("SWYNEX SECURITY ANALYST INTERNSHIP")
print("TASK 01 - INVENTORY LAB ASSETS")
print("--------------------------------")

# Read input data
data = pd.read_csv("Input/practice-data.csv")

# Basic analysis
print("Total Records:", len(data))

# Count unique assets
print("Total Assets:", data["asset"].nunique())

# Generate asset register
asset_register = data.groupby("asset").agg(
    total_events=("event_id", "count"),
    services=("service", lambda x: ", ".join(sorted(x.dropna().unique()))),
    severity=("severity", lambda x: ", ".join(sorted(x.dropna().unique()))),
    event_types=("event_type", lambda x: ", ".join(sorted(x.dropna().unique()))),
    decisions=("decision", lambda x: ", ".join(sorted(x.dropna().unique())))
).reset_index()

# Owner not supplied in original data
asset_register["owner"] = "Not provided"

# Save output
os.makedirs("Output", exist_ok=True)

asset_register.to_csv(
    "Output/asset-register.csv",
    index=False
)

print("\nASSET REGISTER")
print(asset_register.to_string(index=False))

print("\nAsset register generated successfully!")

# STEP 7: VALIDATION TESTING

print("\nVALIDATION TESTING")
print("-------------------------")

# TEST 1: Normal Input
try:
    test_data = pd.read_csv("Input/practice-data.csv")

    if len(test_data) > 0:
        print("T01 - Normal Input: PASS")
    else:
        print("T01 - Normal Input: FAIL")

except Exception as e:
    print("T01 - Normal Input: FAIL", e)


# TEST 2: Empty Input
try:
    empty_data = pd.DataFrame()

    if empty_data.empty:
        print("T02 - Empty Input: PASS")
    else:
        print("T02 - Empty Input: FAIL")

except Exception as e:
    print("T02 - Empty Input: FAIL", e)


# TEST 3: Missing Column
try:
    invalid_data = pd.DataFrame({
        "event_id": ["E001"],
        "asset": ["LAB-01"]
    })

    required_columns = [
        "event_id", "asset", "service",
        "severity", "event_type", "decision"
    ]

    missing_columns = [
        col for col in required_columns
        if col not in invalid_data.columns
    ]

    if missing_columns:
        print("T03 - Missing Column: PASS")
        print("Missing:", missing_columns)
    else:
        print("T03 - Missing Column: FAIL")

except Exception as e:
    print("T03 - Missing Column: FAIL", e)

    # STEP 7: VALIDATION TESTING

print("\nVALIDATION TESTING")
print("-------------------------")

required_columns = [
    "event_id",
    "asset",
    "service",
    "severity",
    "event_type",
    "decision"
]


def validate_data(df):

    if df.empty:
        raise ValueError("Dataset is empty")

    missing = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    if df["event_id"].isna().any():
        raise ValueError("Missing event ID")

    if df["event_id"].duplicated().any():
        raise ValueError("Duplicate event ID")

    return True


# TEST 1: Normal Input

try:
    normal_data = pd.read_csv("Input/practice-data.csv")
    validate_data(normal_data)
    print("T01 - Normal Input: PASS")

except ValueError as e:
    print("T01 - Normal Input: FAIL", e)


# TEST 2: Empty Dataset

try:
    empty_data = pd.DataFrame(columns=required_columns)
    validate_data(empty_data)

    print("T02 - Empty Dataset: FAIL")

except ValueError as e:
    print("T02 - Empty Dataset: PASS")
    print("Reason:", e)


# TEST 3: Duplicate Event ID

try:
    duplicate_data = pd.read_csv("Input/practice-data.csv")

    duplicate_data.loc[1, "event_id"] = (
        duplicate_data.loc[0, "event_id"]
    )

    validate_data(duplicate_data)

    print("T03 - Duplicate ID: FAIL")

except ValueError as e:
    print("T03 - Duplicate ID: PASS")
    print("Reason:", e)