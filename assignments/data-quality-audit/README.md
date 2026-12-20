# 📘 Assignment: Data Quality Audit

## 🎯 Objective

Inspect a CSV dataset to identify missing values, invalid values, and duplicate records before analysis begins.

## 📝 Tasks

### 🛠️ Load and Inspect the Dataset

#### Description
Load `club-members.csv` with Python's `csv` module and store each row for validation.

#### Requirements
Completed program should:

- Open `club-members.csv` using `csv.DictReader`.
- Store the dataset as a list of dictionaries.
- Print the number of records in the dataset.
- Print the column names in the CSV file.

### 🛠️ Detect Data Quality Issues

#### Description
Check each member record for missing fields, invalid ages, invalid email addresses, and duplicate names.

#### Requirements
Completed program should:

- Identify rows where one or more fields are empty.
- Identify rows where `age` is not an integer or is less than 13 or greater than 18.
- Identify rows where `email` does not contain `@`.
- Identify duplicate student names regardless of capitalization or extra whitespace.
- Print an issue label and the affected record or name for each problem found.

### 🛠️ Create an Audit Summary

#### Description
Organize the findings into a concise summary that can be reviewed by a teacher or data analyst.

#### Requirements
Completed program should:

- Print the total number of records checked.
- Print separate counts for missing values, invalid ages, invalid emails, and duplicate names.
- Print `Data quality audit complete` after the summary.
- Example output:
  ```text
  Records checked: 8
  Missing values: 2
  Invalid ages: 2
  Invalid emails: 1
  Duplicate names: 1
  Data quality audit complete
  ```
