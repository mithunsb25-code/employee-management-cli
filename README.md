
# Employee Data Management CLI

## 1. Project Description

The Employee Data Management CLI is a Python command-line application developed as part of the Python Fundamentals for AI Engineering project.

It allows users to manage synthetic employee records through a simple menu-driven interface.

The application supports employee management, input validation, permanent data storage, file exports, logging, and automated testing.

## 2. Features

The application supports the following operations:

- Add new employee records.
- View all employee records.
- Search employees using Employee ID.
- Update existing employee details.
- Delete employee records with confirmation.
- Filter employees using multiple fields.
- Export employee records to JSON.
- Export employee records to CSV.
- Automatically save employee records to JSON.
- Automatically load previously saved employee records.
- Validate employee details and user input.
- Maintain application logs.
- Handle expected exceptions.
- Support older employee records with default values for newly introduced fields.
- Run automated tests using unittest.

### Employee Information

Each employee record contains:

- Employee ID
- Name
- Age
- Department
- Position
- Salary
- Email
- Date of Joining
- Employment Type
- Employment Status

Employment types:
- Full-time
- Part-time
- Contract
- Intern

Employment statuses:
- Active
- On Leave
- Resigned

## 3. Technologies Used

- Python 3
- JSON
- CSV
- Regular Expressions (re)
- datetime
- Logging
- OS module
- unittest

## 4. Project Structure

```text
employee_management_cli/
│
├── main.py
├── README.md
│
├── data/
│   └── employees.json
│
├── tests/
│   └── test_employee_management.py
│
├── exports/
│   ├── employees.json
│   └── employees.csv
│
└── logs/
    └── app.log
```

Note: The data, exports, and logs folders are created automatically when required.

## 5. Requirements

- Python 3.8 or above.
- Visual Studio Code or another Python editor.

No external Python packages are required.

## 6. How to Run the Application

### Step 1: Open the project folder

Open the employee_management_cli folder in Visual Studio Code.

### Step 2: Open the terminal

Select Terminal → New Terminal.

### Step 3: Run the application

Execute:

```bash
python main.py
```

### Step 4: Select an operation

The application displays a menu with nine options:

1. Add Employee
2. View All Employees
3. Search Employee
4. Update Employee
5. Delete Employee
6. Filter Employees
7. Export to JSON
8. Export to CSV
9. Exit

Enter the corresponding number to perform an operation.

## 7. Sample Employee Record

```text
Employee ID: EMP001
Name: Rahul Sharma
Age: 25
Department: Engineering
Position: Python Developer
Salary: 45000
Email: rahul@example.com
Date of Joining: 2024-06-10
Employment Type: Full-time
Employment Status: Active
```

## 8. Permanent Data Storage

Employee records are automatically stored in:

```text
data/employees.json
```

The application automatically:

- Loads previously saved employee records when it starts.
- Saves records when an employee is added.
- Saves changes when an employee is updated.
- Saves changes when an employee is deleted.
- Provides default values for new fields when loading older employee records.

This ensures that employee records remain available even after closing and reopening the application.

## 9. Data Export

The application supports two export formats.

### JSON Export

Select option 7 to export employee records.

File location:

```text
exports/employees.json
```

### CSV Export

Select option 8 to export employee records.

File location:

```text
exports/employees.csv
```

Both export formats support all ten employee fields.

## 10. Logging

Application activities and errors are recorded in:

```text
logs/app.log
```

The logging system records important events such as:

- Application startup and shutdown.
- Employee addition.
- Employee updates.
- Employee deletion.
- Failed employee searches.
- Data loading and saving.
- Data export operations.
- Unexpected application errors.

## 11. Automated Testing

The project uses Python's built-in unittest framework.

To run the automated tests, execute:

```bash
python -m unittest discover -s tests -v
```

The test suite contains 18 automated tests covering:

- Employee addition.
- Duplicate employee ID validation.
- Employee searching.
- Searching for missing employees.
- Employee updating.
- Updating employment details.
- Employee deletion.
- Deletion cancellation.
- Employee filtering.
- Positive integer validation.
- Email validation.
- Valid date input.
- Invalid date validation.
- Employment type validation.
- Employment status validation.
- Loading older employee records.
- JSON export.
- CSV export.

**Test Results:** All 18 automated tests passed successfully.

## 12. Known Limitations

- Employee records are stored in a local JSON file rather than a database.
- The application is designed for single-user command-line interaction.
- JSON and CSV exports are generated when the corresponding menu options are selected.
- The application uses synthetic employee data for demonstration purposes.
- The application does not provide a graphical user interface.

## 13. Future Improvements

Possible improvements include:

- Separating application logic into multiple Python modules.
- Improving test coverage.
- Introducing database integration.
- Adding a graphical user interface.
- Implementing employee authentication and access control.

## 14. Conclusion

This project demonstrates practical Python programming concepts, including functions, lists, dictionaries, modules, file handling, JSON and CSV processing, input validation, exception handling, logging, date validation, and automated testing.

It also demonstrates permanent data storage and the development of a menu-driven command-line application.

The project provides a foundation for developing more advanced Python applications.
