# SWYNEX Security Analyst Internship

## Task 01 – Inventory Lab Assets

### 1. Project Overview
This project is part of the SWYNEX Security Analyst Internship.

The objective is to analyse supplied fictional practice data and prepare an Asset Register.

This is a simulated authorized practice lab project, not a real client engagement.

### 2. Tools and Technologies
- Python 3.14
- Pandas
- Visual Studio Code
- Microsoft Excel
- GitHub

### 3. Input Files
The following files were used:

- practice-data.csv
- data-dictionary.csv
- validation-template.csv

### 4. Project Analysis
The supplied practice dataset contains:

- Total Records: 24
- Total Unique Assets: 3

Identified Assets:

| Asset | Total Events |
|---|---:|
| LAB-01 | 8 |
| LAB-02 | 10 |
| LAB-03 | 6 |

### 5. Asset Ownership
The supplied input does not contain an owner field.

Therefore, asset ownership is recorded as "Not provided" instead of assuming or inventing owner information.

### 6. Validation Testing

Three validation cases were performed:

| Test ID | Test Case | Expected Result | Observed Result |
|---|---|---|---|
| T01 | Normal Input | Process dataset successfully | 24 records processed |
| T02 | Empty Dataset | Reject empty dataset | Dataset is empty |
| T03 | Duplicate Event ID | Reject duplicate ID | Duplicate event ID detected |

All three tests passed according to their expected results.

### 7. Assumptions and Limitations

- Only supplied fictional assets were considered.
- Original input files were preserved.
- Empty datasets are rejected.
- Duplicate event IDs are rejected.
- Asset ownership information was not available.
- No real accounts or production systems were accessed.

### 8. How to Run

Install Pandas:

```bash
python -m pip install pandas
```

Run the program:

```bash
python main.py
```

The generated Asset Register is saved in:

`Output/asset-register.csv`

### 9. Project Deliverables

- Asset Register
- Python source code
- Validation evidence
- Input datasets
- README documentation

### 10. Conclusion

The project demonstrates basic asset inventory preparation, CSV data analysis, Python programming and data validation in a simulated cybersecurity lab environment.

**Internship:** SWYNEX Security Analyst Internship

**Project:** Task 01 – Inventory Lab Assets