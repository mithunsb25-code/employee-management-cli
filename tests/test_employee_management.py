
import unittest
from unittest.mock import patch
from contextlib import redirect_stdout
from io import StringIO
import tempfile
import json
import os
import csv

import main


# ==========================================
# EMPLOYEE MANAGEMENT SYSTEM TESTS
# ==========================================

class TestEmployeeManagement(unittest.TestCase):

    # Create sample employee records before each test
    def setUp(self):

        self.employees = [
        {
            "id": "EMP001",
            "name": "Rahul Sharma",
            "age": 25,
            "department": "Engineering",
            "position": "Python Developer",
            "salary": 45000.0,
            "email": "rahul@example.com",
            "date_of_joining": main.NOT_RECORDED,
            "employment_type": main.NOT_SPECIFIED,
            "employment_status": main.NOT_SPECIFIED
        },
        {
            "id": "EMP002",
            "name": "Priya Singh",
            "age": 29,
            "department": "HR",
            "position": "HR Manager",
            "salary": 55000.0,
            "email": "priya@example.com",
            "date_of_joining": main.NOT_RECORDED,
            "employment_type": main.NOT_SPECIFIED,
            "employment_status": main.NOT_SPECIFIED
        },
        {
            "id": "EMP003",
            "name": "Amit Kumar",
            "age": 32,
            "department": "Engineering",
            "position": "DevOps Engineer",
            "salary": 65000.0,
            "email": "amit@example.com",
            "date_of_joining": main.NOT_RECORDED,
            "employment_type": main.NOT_SPECIFIED,
            "employment_status": main.NOT_SPECIFIED
        }
    ]

    # ======================================
    # TEST 1: ADD EMPLOYEE
    # ======================================

    def test_add_employee(self):

        inputs = [
            "EMP004",
            "Maya Chen",
            "27",
            "Finance",
            "Analyst",
            "48000",
            "maya@example.com",
            "2025-04-15",
            "Full-time",
            "Active"
        ]

        with patch("main.save_employees", return_value=True):
            with patch("builtins.input", side_effect=inputs):
                with redirect_stdout(StringIO()):
                    main.add_employee(self.employees)

        self.assertEqual(len(self.employees), 4)

        employee = self.employees[-1]

        self.assertEqual(employee["id"], "EMP004")
        self.assertEqual(employee["name"], "Maya Chen")
        self.assertEqual(employee["date_of_joining"], "2025-04-15")
        self.assertEqual(employee["employment_type"], "Full-time")
        self.assertEqual(employee["employment_status"], "Active")

    # ======================================
    # TEST 2: PREVENT DUPLICATE EMPLOYEE ID
    # ======================================

    def test_duplicate_employee_id(self):

        inputs = [
            "emp001",
            "EMP004",
            "Maya Chen",
            "27",
            "Finance",
            "Analyst",
            "48000",
            "maya@example.com",
            "2025-04-15",
            "Full-time",
            "Active"
        ]

        output = StringIO()

        with patch("main.save_employees", return_value=True):
            with patch("builtins.input", side_effect=inputs):
                with redirect_stdout(output):
                    main.add_employee(self.employees)

        self.assertEqual(len(self.employees), 4)

        self.assertIn(
            "This employee ID already exists",
            output.getvalue()
        )

    # ======================================
    # TEST 3: SEARCH EXISTING EMPLOYEE
    # ======================================

    def test_search_employee(self):

        output = StringIO()

        with patch("builtins.input", return_value="EMP001"):
            with redirect_stdout(output):
                main.search_employee(self.employees)

        self.assertIn(
            "Employee found successfully!",
            output.getvalue()
        )

        self.assertIn(
            "Rahul Sharma",
            output.getvalue()
        )

    # ======================================
    # TEST 4: SEARCH MISSING EMPLOYEE
    # ======================================

    def test_search_missing_employee(self):

        output = StringIO()

        with patch("builtins.input", return_value="EMP999"):
            with patch("main.logging.warning"):
                with redirect_stdout(output):
                    main.search_employee(self.employees)

        self.assertIn(
            "Employee not found.",
            output.getvalue()
        )

    # ======================================
    # TEST 5: UPDATE EMPLOYEE
    # ======================================

    def test_update_employee(self):

        inputs = [
            "EMP001",
            "Rahul Updated",
            "",
            "",
            "",
            "50000",
            "",
            "",
            "",
            ""
        ]

        with patch("main.save_employees", return_value=True):
            with patch("builtins.input", side_effect=inputs):
                with redirect_stdout(StringIO()):
                    main.update_employee(self.employees)

        self.assertEqual(
            self.employees[0]["name"],
            "Rahul Updated"
        )

        self.assertEqual(
            self.employees[0]["salary"],
            50000.0
        )

        self.assertEqual(
            self.employees[0]["age"],
            25
        )

    # ======================================
    # TEST 6: UPDATE NEW EMPLOYMENT FIELDS
    # ======================================

    def test_update_employment_details(self):

        inputs = [
            "EMP001",
            "",
            "",
            "",
            "",
            "",
            "",
            "2024-06-10",
            "Full-time",
            "Active"
        ]

        with patch("main.save_employees", return_value=True):
            with patch("builtins.input", side_effect=inputs):
                with redirect_stdout(StringIO()):
                    main.update_employee(self.employees)

        employee = self.employees[0]

        self.assertEqual(
            employee["date_of_joining"],
            "2024-06-10"
        )

        self.assertEqual(
            employee["employment_type"],
            "Full-time"
        )

        self.assertEqual(
            employee["employment_status"],
            "Active"
        )

    # ======================================
    # TEST 7: DELETE EMPLOYEE
    # ======================================

    def test_delete_employee(self):

        inputs = ["EMP002", "yes"]

        with patch("main.save_employees", return_value=True):
            with patch("builtins.input", side_effect=inputs):
                with redirect_stdout(StringIO()):
                    main.delete_employee(self.employees)

        self.assertEqual(len(self.employees), 2)

        employee_ids = [
            employee["id"]
            for employee in self.employees
        ]

        self.assertNotIn("EMP002", employee_ids)

    # ======================================
    # TEST 8: CANCEL EMPLOYEE DELETION
    # ======================================

    def test_cancel_employee_deletion(self):

        inputs = ["EMP001", "no"]

        with patch("builtins.input", side_effect=inputs):
            with redirect_stdout(StringIO()):
                main.delete_employee(self.employees)

        self.assertEqual(len(self.employees), 3)

    # ======================================
    # TEST 9: FILTER EMPLOYEES
    # ======================================

    def test_filter_employees(self):

        inputs = [
            "",
            "Engineering",
            "",
            "",
            "",
            "40000",
            "50000",
            "",
            ""
        ]

        output = StringIO()

        with patch("builtins.input", side_effect=inputs):
            with redirect_stdout(output):
                main.filter_employees(self.employees)

        result = output.getvalue()

        self.assertIn("Rahul Sharma", result)
        self.assertNotIn("Amit Kumar", result)
        self.assertIn("Total Matching Employees: 1", result)

    # ======================================
    # TEST 10: AGE INPUT VALIDATION
    # ======================================

    def test_positive_integer_validation(self):

        inputs = ["abc", "0", "26"]

        output = StringIO()

        with patch("builtins.input", side_effect=inputs):
            with redirect_stdout(output):
                result = main.get_positive_integer("Enter age: ")

        self.assertEqual(result, 26)

        self.assertIn(
            "Please enter a valid integer",
            output.getvalue()
        )

    # ======================================
    # TEST 11: EMAIL VALIDATION
    # ======================================

    def test_email_validation(self):

        inputs = [
            "bad@.com",
            "valid@example.com"
        ]

        output = StringIO()

        with patch("builtins.input", side_effect=inputs):
            with redirect_stdout(output):
                result = main.get_valid_email()

        self.assertEqual(result, "valid@example.com")

        self.assertIn(
            "Please enter a valid email address",
            output.getvalue()
        )

    # ======================================
    # TEST 12: VALID DATE OF JOINING
    # ======================================

    def test_valid_date(self):

        with patch(
            "builtins.input",
            return_value="2024-06-10"
        ):
            result = main.get_valid_date("Enter date: ")

        self.assertEqual(result, "2024-06-10")

    # ======================================
    # TEST 13: INVALID DATE INPUT
    # ======================================

    def test_invalid_date_validation(self):

        inputs = [
            "10-06-2024",
            "2024-06-10"
        ]

        output = StringIO()

        with patch("builtins.input", side_effect=inputs):
            with redirect_stdout(output):
                result = main.get_valid_date("Enter date: ")

        self.assertEqual(result, "2024-06-10")

        self.assertIn(
            "Enter a valid date",
            output.getvalue()
        )

    # ======================================
    # TEST 14: EMPLOYMENT TYPE VALIDATION
    # ======================================

    def test_employment_type_validation(self):

        inputs = [
            "Permanent",
            "Full-time"
        ]

        output = StringIO()

        with patch("builtins.input", side_effect=inputs):
            with redirect_stdout(output):
                result = main.get_valid_choice(
                    "Employment type: ",
                    main.EMPLOYMENT_TYPES
                )

        self.assertEqual(result, "Full-time")

        self.assertIn(
            "Please choose one of the listed options",
            output.getvalue()
        )

    # ======================================
    # TEST 15: EMPLOYMENT STATUS VALIDATION
    # ======================================

    def test_employment_status_validation(self):

        inputs = [
            "Working",
            "Active"
        ]

        output = StringIO()

        with patch("builtins.input", side_effect=inputs):
            with redirect_stdout(output):
                result = main.get_valid_choice(
                    "Employment status: ",
                    main.EMPLOYMENT_STATUSES
                )

        self.assertEqual(result, "Active")

        self.assertIn(
            "Please choose one of the listed options",
            output.getvalue()
        )

    # ======================================
    # TEST 16: LOAD OLDER EMPLOYEE RECORDS
    # ======================================

    def test_load_old_employee_records(self):

        old_employee = {
            "id": "EMP010",
            "name": "Old Employee",
            "age": 30,
            "department": "Finance",
            "position": "Accountant",
            "salary": 40000.0,
            "email": "old@example.com"
        }

        with tempfile.TemporaryDirectory() as directory:

            file_path = os.path.join(
                directory,
                "employees.json"
            )

            with open(file_path, "w", encoding="utf-8") as file:
                json.dump([old_employee], file)

            with patch("main.DATA_FILE", file_path):
                with patch("main.os.makedirs"):
                    loaded = main.load_employees()

        self.assertEqual(len(loaded), 1)

        self.assertEqual(
            loaded[0]["id"],
            "EMP010"
        )

        self.assertEqual(
            loaded[0]["date_of_joining"],
            main.NOT_RECORDED
        )

        self.assertEqual(
            loaded[0]["employment_type"],
            main.NOT_SPECIFIED
        )

        self.assertEqual(
            loaded[0]["employment_status"],
            main.NOT_SPECIFIED
        )

    # ======================================
    # TEST 17: JSON EXPORT
    # ======================================

    def test_json_export(self):

        with tempfile.TemporaryDirectory() as directory:

            file_path = os.path.join(
                directory,
                "employees.json"
            )

            with patch("main.os.makedirs"):
                with patch("main.os.path.join", return_value=file_path):
                    with redirect_stdout(StringIO()):
                        main.export_to_json(self.employees)

            with open(file_path, "r", encoding="utf-8") as file:
                exported = json.load(file)

        self.assertEqual(len(exported), 3)

        # Existing records receive defaults when loaded.
        self.assertIn(
            "date_of_joining",
            exported[0]
        )

        self.assertIn(
            "employment_type",
            exported[0]
        )

        self.assertIn(
            "employment_status",
            exported[0]
        )

    # ======================================
    # TEST 18: CSV EXPORT
    # ======================================

    def test_csv_export(self):

        with tempfile.TemporaryDirectory() as directory:

            file_path = os.path.join(
                directory,
                "employees.csv"
            )

            with patch("main.os.makedirs"):
                with patch("main.os.path.join", return_value=file_path):
                    with redirect_stdout(StringIO()):
                        main.export_to_csv(self.employees)

            with open(
                file_path,
                "r",
                newline="",
                encoding="utf-8"
            ) as file:

                reader = csv.DictReader(file)

                rows = list(reader)

                headers = reader.fieldnames

        self.assertEqual(len(rows), 3)

        self.assertIn("date_of_joining", headers)
        self.assertIn("employment_type", headers)
        self.assertIn("employment_status", headers)


# ==========================================
# RUN TESTS
# ==========================================

if __name__ == "__main__":

    unittest.main()
