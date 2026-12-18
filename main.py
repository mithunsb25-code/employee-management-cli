
import csv
import json
import logging
import os
import re

# ==========================================
# EMPLOYEE DATA MANAGEMENT CLI
# Project 1 - Python Fundamentals for AI Engineering
# ==========================================

# Store employee records in memory
employees = []

# ==========================================
# PERMANENT DATA STORAGE
# ==========================================

DATA_FILE = os.path.join("data", "employees.json")

# Email validation pattern
EMAIL_PATTERN = (
    r"^[A-Za-z0-9_%+-]+"
    r"(?:\.[A-Za-z0-9_%+-]+)*"
    r"@[A-Za-z0-9]"
    r"(?:[A-Za-z0-9-]*[A-Za-z0-9])?"
    r"(?:\.[A-Za-z0-9]"
    r"(?:[A-Za-z0-9-]*[A-Za-z0-9])?)+$"
)


def load_employees():
    """Load and validate employee records from JSON storage."""

    required_fields = {
        "id", "name", "age", "department",
        "position", "salary", "email"
    }

    try:
        os.makedirs("data", exist_ok=True)

        if not os.path.exists(DATA_FILE):
            return []

        with open(DATA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError("Employee data must be a list.")

        # Validate every employee record
        for employee in data:

            if not isinstance(employee, dict):
                raise ValueError(
                    "An employee record is not a dictionary."
                )

            if not required_fields.issubset(employee.keys()):
                raise ValueError(
                    "An employee record is missing required fields."
                )

            # Validate text fields
            text_fields = (
                "id", "name", "department", "position", "email"
            )

            for field in text_fields:
                if (
                    not isinstance(employee[field], str)
                    or not employee[field].strip()
                ):
                    raise ValueError(
                        f"Invalid employee field: {field}"
                    )

            # Validate age
            age = employee["age"]

            if (
                not isinstance(age, int)
                or isinstance(age, bool)
                or age <= 0
            ):
                raise ValueError(
                    "Employee age must be a positive integer."
                )

            # Validate salary
            salary = employee["salary"]

            if (
                not isinstance(salary, (int, float))
                or isinstance(salary, bool)
                or salary < 0
                or salary == float("inf")
                or salary != salary
            ):
                raise ValueError(
                    "Employee salary must be a valid non-negative number."
                )

            # Validate email
            if not re.fullmatch(EMAIL_PATTERN, employee["email"]):
                raise ValueError(
                    "An employee record contains an invalid email."
                )

        # Check for duplicate employee IDs
        employee_ids = [
            employee["id"].casefold()
            for employee in data
        ]

        if len(employee_ids) != len(set(employee_ids)):
            raise ValueError(
                "Duplicate employee IDs found in storage."
            )

        logging.info(
            "Employee records loaded: %s",
            len(data)
        )

        return data

    except (OSError, json.JSONDecodeError, ValueError) as error:

        logging.exception("Could not load employee data")

        print(
            f"Warning: Could not load employee data: {error}"
        )

        return []


def save_employees(employees):
    """Save employee records safely and return success status."""

    temporary_file = DATA_FILE + ".tmp"

    try:
        os.makedirs("data", exist_ok=True)

        # Write data to a temporary file first
        with open(
            temporary_file,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                employees,
                file,
                indent=4,
                ensure_ascii=False,
                allow_nan=False
            )

        # Replace original file only after successful writing
        os.replace(temporary_file, DATA_FILE)

        logging.info(
            "Employee records saved successfully: %s",
            len(employees)
        )

        return True

    except (OSError, TypeError, ValueError):

        logging.exception("Could not save employee data")

        # Remove temporary file if saving fails
        if os.path.exists(temporary_file):

            try:
                os.remove(temporary_file)

            except OSError:
                logging.exception(
                    "Could not remove temporary file"
                )

        print("Error: Employee data could not be saved.")

        return False


# ==========================================
# 1. LOGGING CONFIGURATION
# ==========================================

def setup_logging():
    """Configure application logging."""

    try:
        os.makedirs("logs", exist_ok=True)

        logging.basicConfig(
            filename=os.path.join("logs", "app.log"),
            level=logging.INFO,
            format="%(asctime)s - %(levelname)s - %(message)s",
            encoding="utf-8"
        )

    except OSError as error:

        print(
            f"Warning: Could not create log file: {error}"
        )

        logging.basicConfig(
            level=logging.INFO,
            format="%(asctime)s - %(levelname)s - %(message)s"
        )


# ==========================================
# 2. DISPLAY APPLICATION TITLE
# ==========================================

def display_title():

    print("\n" + "=" * 45)
    print("       EMPLOYEE MANAGEMENT SYSTEM")
    print("=" * 45)


# ==========================================
# 3. DISPLAY APPLICATION MENU
# ==========================================

def display_menu():

    print("\n1. Add Employee")
    print("2. View All Employees")
    print("3. Search Employee")
    print("4. Update Employee")
    print("5. Delete Employee")
    print("6. Filter Employees")
    print("7. Export to JSON")
    print("8. Export to CSV")
    print("9. Exit")


# ==========================================
# 4. INPUT VALIDATION FUNCTIONS
# ==========================================

def get_valid_name(prompt):

    while True:

        name = input(prompt).strip()

        if name and all(
            char.isalpha() or char.isspace()
            for char in name
        ):
            return name

        print(
            "Error: Name must contain only letters and spaces."
        )


def get_positive_integer(prompt):

    while True:

        try:
            value = int(input(prompt))

            if value > 0:
                return value

            print(
                "Error: Enter a number greater than zero."
            )

        except ValueError:

            print(
                "Error: Please enter a valid integer."
            )


def get_non_negative_number(prompt):

    while True:

        try:
            value = float(input(prompt))

            if value >= 0 and value != float("inf"):
                return value

            print(
                "Error: Enter a valid non-negative number."
            )

        except ValueError:

            print(
                "Error: Please enter a valid number."
            )


def get_non_empty_input(prompt):

    while True:

        value = input(prompt).strip()

        if value:
            return value

        print(
            "Error: This field cannot be empty."
        )


# ==========================================
# 5. GET VALID EMAIL
# ==========================================

def get_valid_email():

    while True:

        email = get_non_empty_input("Enter email: ")

        if re.fullmatch(EMAIL_PATTERN, email):
            return email

        print(
            "Error: Please enter a valid email address."
        )


# ==========================================
# 6. OPTIONAL INPUT FUNCTIONS FOR UPDATING
# ==========================================

def get_optional_text(prompt):

    value = input(prompt).strip()

    return value if value else None


def get_optional_valid_name(prompt):

    while True:

        name = input(prompt).strip()

        if not name:
            return None

        if all(
            char.isalpha() or char.isspace()
            for char in name
        ):
            return name

        print(
            "Error: Name must contain only letters and spaces."
        )


def get_optional_positive_integer(prompt):

    while True:

        value = input(prompt).strip()

        if not value:
            return None

        try:
            number = int(value)

            if number > 0:
                return number

            print(
                "Error: Enter a number greater than zero."
            )

        except ValueError:

            print(
                "Error: Please enter a valid integer."
            )


def get_optional_non_negative_number(prompt):

    while True:

        value = input(prompt).strip()

        if not value:
            return None

        try:
            number = float(value)

            if number >= 0 and number != float("inf"):
                return number

            print(
                "Error: Enter a valid non-negative number."
            )

        except ValueError:

            print(
                "Error: Please enter a valid number."
            )


def get_optional_email(prompt):

    while True:

        email = input(prompt).strip()

        if not email:
            return None

        if re.fullmatch(EMAIL_PATTERN, email):
            return email

        print(
            "Error: Please enter a valid email address."
        )


# ==========================================
# 7. ADD EMPLOYEE
# ==========================================

def add_employee(employees):

    print("\n--- ADD NEW EMPLOYEE ---")

    # Get unique employee ID
    while True:

        employee_id = get_non_empty_input(
            "Enter employee ID: "
        )

        exists = any(
            employee["id"].casefold() == employee_id.casefold()
            for employee in employees
        )

        if not exists:
            break

        print(
            "Error: This employee ID already exists."
        )

    # Collect employee information
    name = get_valid_name("Enter employee name: ")

    age = get_positive_integer("Enter employee age: ")

    department = get_non_empty_input(
        "Enter department: "
    )

    position = get_non_empty_input(
        "Enter position: "
    )

    salary = get_non_negative_number(
        "Enter salary: "
    )

    email = get_valid_email()

    # Create employee dictionary
    employee = {
        "id": employee_id,
        "name": name,
        "age": age,
        "department": department,
        "position": position,
        "salary": salary,
        "email": email
    }

    # Add employee to list
    employees.append(employee)

    # Save employee data
    if not save_employees(employees):

        employees.remove(employee)

        logging.error(
            "Employee addition rolled back: ID=%s",
            employee["id"]
        )

        print(
            "\nEmployee was not added because saving failed."
        )

        return

    logging.info(
        "Employee added successfully: ID=%s",
        employee["id"]
    )

    print("\nEmployee added successfully!")

    print("\nEmployee Details:")
    print("-" * 30)

    for key, value in employee.items():
        print(f"{key.capitalize()}: {value}")

    print("-" * 30)


# ==========================================
# 8. VIEW ALL EMPLOYEES
# ==========================================

def view_all_employees(employees):

    print("\n--- ALL EMPLOYEE RECORDS ---")

    if not employees:

        print("No employee records found.")
        return

    for employee in employees:

        print("\n" + "-" * 40)

        print(f"Employee ID : {employee['id']}")
        print(f"Name        : {employee['name']}")
        print(f"Age         : {employee['age']}")
        print(f"Department  : {employee['department']}")
        print(f"Position    : {employee['position']}")
        print(f"Salary      : {employee['salary']}")
        print(f"Email       : {employee['email']}")

        print("-" * 40)

    print(
        f"\nTotal Employees: {len(employees)}"
    )


# ==========================================
# 9. SEARCH EMPLOYEE BY ID
# ==========================================

def search_employee(employees):

    print("\n--- SEARCH EMPLOYEE ---")

    if not employees:

        print("No employee records available.")
        return

    search_id = get_non_empty_input(
        "Enter employee ID to search: "
    )

    for employee in employees:

        if employee["id"].casefold() == search_id.casefold():

            logging.info(
                "Employee search successful: ID=%s",
                employee["id"]
            )

            print("\nEmployee found successfully!")

            print("-" * 40)

            print(f"Employee ID : {employee['id']}")
            print(f"Name        : {employee['name']}")
            print(f"Age         : {employee['age']}")
            print(f"Department  : {employee['department']}")
            print(f"Position    : {employee['position']}")
            print(f"Salary      : {employee['salary']}")
            print(f"Email       : {employee['email']}")

            print("-" * 40)

            return

    logging.warning(
        "Employee search failed: ID=%s",
        search_id
    )

    print("\nEmployee not found.")


# ==========================================
# 10. UPDATE EMPLOYEE
# ==========================================

def update_employee(employees):

    print("\n--- UPDATE EMPLOYEE ---")

    if not employees:

        print("No employee records available.")
        return

    search_id = get_non_empty_input(
        "Enter employee ID to update: "
    )

    for employee in employees:

        if employee["id"].casefold() == search_id.casefold():

            # Keep original details for rollback
            original_employee = employee.copy()

            print("\nEmployee found!")

            print(
                "Press Enter to keep the existing value."
            )

            # Update name
            new_name = get_optional_valid_name(
                f"New name [{employee['name']}]: "
            )

            if new_name is not None:
                employee["name"] = new_name

            # Update age
            new_age = get_optional_positive_integer(
                f"New age [{employee['age']}]: "
            )

            if new_age is not None:
                employee["age"] = new_age

            # Update department
            new_department = get_optional_text(
                f"New department [{employee['department']}]: "
            )

            if new_department is not None:
                employee["department"] = new_department

            # Update position
            new_position = get_optional_text(
                f"New position [{employee['position']}]: "
            )

            if new_position is not None:
                employee["position"] = new_position

            # Update salary
            new_salary = get_optional_non_negative_number(
                f"New salary [{employee['salary']}]: "
            )

            if new_salary is not None:
                employee["salary"] = new_salary

            # Update email
            new_email = get_optional_email(
                f"New email [{employee['email']}]: "
            )

            if new_email is not None:
                employee["email"] = new_email

            # Save updated employee details
            if not save_employees(employees):

                # Restore original employee details
                employee.clear()
                employee.update(original_employee)

                logging.error(
                    "Employee update rolled back: ID=%s",
                    employee["id"]
                )

                print(
                    "\nEmployee update was cancelled because saving failed."
                )

                return

            logging.info(
                "Employee updated successfully: ID=%s",
                employee["id"]
            )

            print("\nEmployee updated successfully!")

            print("\nUpdated Employee Details:")
            print("-" * 40)

            for key, value in employee.items():
                print(f"{key.capitalize():12}: {value}")

            print("-" * 40)

            return

    logging.warning(
        "Employee update failed; ID not found: %s",
        search_id
    )

    print("\nEmployee not found.")


# ==========================================
# 11. DELETE EMPLOYEE
# ==========================================

def delete_employee(employees):

    print("\n--- DELETE EMPLOYEE ---")

    if not employees:

        print("No employee records available.")
        return

    employee_id = get_non_empty_input(
        "Enter employee ID to delete: "
    )

    for employee in employees:

        if employee["id"].casefold() == employee_id.casefold():

            print("\nEmployee found!")

            print("-" * 40)

            print(f"Employee ID : {employee['id']}")
            print(f"Name        : {employee['name']}")
            print(f"Department  : {employee['department']}")
            print(f"Position    : {employee['position']}")

            print("-" * 40)

            confirmation = input(
                "\nAre you sure you want to delete this employee? (yes/no): "
            ).strip().casefold()

            if confirmation == "yes":

                # Remember original list position
                employee_index = employees.index(employee)

                employees.remove(employee)

                # Save updated employee list
                if not save_employees(employees):

                    # Restore employee if saving fails
                    employees.insert(
                        employee_index,
                        employee
                    )

                    logging.error(
                        "Employee deletion rolled back: ID=%s",
                        employee["id"]
                    )

                    print(
                        "\nEmployee was not deleted because saving failed."
                    )

                    return

                logging.info(
                    "Employee deleted successfully: ID=%s",
                    employee["id"]
                )

                print(
                    "\nEmployee deleted successfully!"
                )

            elif confirmation == "no":

                logging.info(
                    "Employee deletion cancelled: ID=%s",
                    employee["id"]
                )

                print(
                    "\nEmployee deletion cancelled."
                )

            else:

                logging.warning(
                    "Invalid deletion confirmation for employee ID=%s",
                    employee["id"]
                )

                print(
                    "\nInvalid confirmation. Employee was not deleted."
                )

            return

    logging.warning(
        "Employee deletion failed; ID not found: %s",
        employee_id
    )

    print("\nEmployee not found.")


# ==========================================
# 12. FILTER EMPLOYEES
# ==========================================

def filter_employees(employees):

    print("\n--- FILTER EMPLOYEES ---")

    if not employees:

        print("No employee records available.")
        return

    print("\nEnter filter criteria.")
    print("Press Enter to skip any field.")

    name = get_optional_text(
        "Employee name: "
    )

    department = get_optional_text(
        "Department: "
    )

    position = get_optional_text(
        "Position: "
    )

    min_age = get_optional_positive_integer(
        "Minimum age: "
    )

    max_age = get_optional_positive_integer(
        "Maximum age: "
    )

    min_salary = get_optional_non_negative_number(
        "Minimum salary: "
    )

    max_salary = get_optional_non_negative_number(
        "Maximum salary: "
    )

    # Check whether at least one filter was provided
    filters = [
        name,
        department,
        position,
        min_age,
        max_age,
        min_salary,
        max_salary
    ]

    if all(value is None for value in filters):

        print(
            "\nPlease enter at least one filter."
        )

        return

    # Validate age range
    if min_age is not None and max_age is not None:

        if min_age > max_age:

            print(
                "\nError: Minimum age cannot exceed maximum age."
            )

            return

    # Validate salary range
    if min_salary is not None and max_salary is not None:

        if min_salary > max_salary:

            print(
                "\nError: Minimum salary cannot exceed maximum salary."
            )

            return

    # Apply all selected filters
    filtered_employees = [
        employee
        for employee in employees

        if (
            (name is None or name.casefold() in employee["name"].casefold())

            and (
                department is None
                or department.casefold() == employee["department"].casefold()
            )

            and (
                position is None
                or position.casefold() == employee["position"].casefold()
            )

            and (
                min_age is None
                or employee["age"] >= min_age
            )

            and (
                max_age is None
                or employee["age"] <= max_age
            )

            and (
                min_salary is None
                or employee["salary"] >= min_salary
            )

            and (
                max_salary is None
                or employee["salary"] <= max_salary
            )
        )
    ]

    if not filtered_employees:

        logging.info(
            "Employee filter completed: no matching records"
        )

        print(
            "\nNo employees match your filters."
        )

        return

    logging.info(
        "Employee filter completed: %s matching record(s)",
        len(filtered_employees)
    )

    print("\n--- FILTER RESULTS ---")

    for employee in filtered_employees:

        print("\n" + "-" * 40)

        print(f"Employee ID : {employee['id']}")
        print(f"Name        : {employee['name']}")
        print(f"Age         : {employee['age']}")
        print(f"Department  : {employee['department']}")
        print(f"Position    : {employee['position']}")
        print(f"Salary      : {employee['salary']}")
        print(f"Email       : {employee['email']}")

        print("-" * 40)

    print(
        f"\nTotal Matching Employees: {len(filtered_employees)}"
    )


# ==========================================
# 13. EXPORT EMPLOYEES TO JSON
# ==========================================

def export_to_json(employees):

    print("\n--- EXPORT EMPLOYEES TO JSON ---")

    if not employees:

        logging.warning(
            "JSON export requested with no employee records"
        )

        print(
            "No employee records available to export."
        )

        return

    try:

        os.makedirs("exports", exist_ok=True)

        file_path = os.path.join(
            "exports",
            "employees.json"
        )

        with open(
            file_path,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                employees,
                file,
                indent=4,
                ensure_ascii=False,
                allow_nan=False
            )

        logging.info(
            "Employee data exported successfully to JSON"
        )

        print(
            "\nEmployee data exported successfully!"
        )

        print(
            f"File location: {file_path}"
        )

    except (OSError, TypeError, ValueError):

        logging.exception(
            "JSON export failed"
        )

        print(
            "Error exporting JSON. "
            "Please check logs/app.log for details."
        )


# ==========================================
# 14. EXPORT EMPLOYEES TO CSV
# ==========================================

def export_to_csv(employees):

    print("\n--- EXPORT EMPLOYEES TO CSV ---")

    if not employees:

        logging.warning(
            "CSV export requested with no employee records"
        )

        print(
            "No employee records available to export."
        )

        return

    try:

        os.makedirs("exports", exist_ok=True)

        file_path = os.path.join(
            "exports",
            "employees.csv"
        )

        fieldnames = [
            "id",
            "name",
            "age",
            "department",
            "position",
            "salary",
            "email"
        ]

        with open(
            file_path,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.DictWriter(
                file,
                fieldnames=fieldnames
            )

            writer.writeheader()

            writer.writerows(employees)

        logging.info(
            "Employee data exported successfully to CSV"
        )

        print(
            "\nEmployee data exported successfully!"
        )

        print(
            f"File location: {file_path}"
        )

    except (OSError, csv.Error, ValueError, TypeError):

        logging.exception(
            "CSV export failed"
        )

        print(
            "Error exporting CSV. "
            "Please check logs/app.log for details."
        )


# ==========================================
# 15. MAIN APPLICATION
# ==========================================

def main():

    while True:

        display_title()
        display_menu()

        choice = input(
            "\nEnter your choice: "
        ).strip()

        if choice == "1":

            add_employee(employees)

        elif choice == "2":

            view_all_employees(employees)

        elif choice == "3":

            search_employee(employees)

        elif choice == "4":

            update_employee(employees)

        elif choice == "5":

            delete_employee(employees)

        elif choice == "6":

            filter_employees(employees)

        elif choice == "7":

            export_to_json(employees)

        elif choice == "8":

            export_to_csv(employees)

        elif choice == "9":

            print(
                "\nThank you for using Employee Management System!"
            )

            break

        else:

            logging.warning(
                "Invalid menu choice entered: %s",
                choice
            )

            print(
                "\nInvalid choice. Please select 1 to 9."
            )


# ==========================================
# 16. APPLICATION ENTRY POINT
# ==========================================

if __name__ == "__main__":

    # Configure logging
    setup_logging()

    # Load previously saved employee records
    employees.extend(load_employees())

    logging.info(
        "Employee Management System started"
    )

    try:

        main()

    except Exception:

        logging.exception(
            "Unexpected application error"
        )

        print(
            "\nAn unexpected error occurred."
        )

        print(
            "Please check logs/app.log for details."
        )

    finally:

        logging.info(
            "Employee Management System stopped"
        )
