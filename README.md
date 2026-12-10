
# Expense Tracker

## Description
A simple Python-based expense tracker developed as Task 02
of the Python Programming Internship at UpStartInterns.

## Features
- Records expenses with date, category and amount.
- Stores expense records as dictionaries.
- Validates dates and amounts before saving.
- Calculates total spending by category.
- Exports expense records to a CSV file.

## Technologies Used
- Python 3
- CSV Module
- Datetime Module
- Math Module

## How to Run

1. Download or clone this repository.
2. Open the project folder in a terminal.
3. Run the following command:

   python expense_tracker.py

4. Enter the expense details.
5. Open the generated expenses.csv file to view the records.

## Design Decisions
- Dates are entered in YYYY-MM-DD format.
- Only positive, finite amounts are accepted.
- Dictionaries are used to store individual expenses.
- CSV format allows records to be opened in Excel.
- Each run creates or replaces the CSV with the current expenses.

## Author
Cheekati Siddhartha

## Internship
UpStartInterns - Python Programming
Task 02 - Expense Tracker