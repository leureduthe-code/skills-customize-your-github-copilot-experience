# Starter Code for Data Quality Audit

import csv

DATA_FILE = "club-members.csv"


def load_members(filename):
    """Load member records from a CSV file."""
    with open(filename, newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        return list(reader), reader.fieldnames


def find_missing_values(members):
    # TODO: Return a list of records with one or more empty fields.
    pass


def find_invalid_ages(members):
    # TODO: Return a list of records with an age outside 13–18
    # or an age that cannot be converted to an integer.
    pass


def find_invalid_emails(members):
    # TODO: Return a list of records whose email does not contain '@'.
    pass


def find_duplicate_names(members):
    # TODO: Return a list of names that appear more than once.
    pass


def main():
    members, fieldnames = load_members(DATA_FILE)

    print("Column names:", ", ".join(fieldnames))
    print("Records checked:", len(members))

    # TODO: Call the audit functions and print the issue counts.


if __name__ == "__main__":
    main()
