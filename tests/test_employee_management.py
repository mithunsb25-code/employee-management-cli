
import unittest
from unittest.mock import patch
from contextlib import redirect_stdout
from io import StringIO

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
                "email": "rahul@example.com"
            },
            {
                "id": "EMP002",
                "name": "Priya Singh",
                "age": 29,
                "department": "HR",
                "position": "HR Manager",
                "salary": 55000.0,
                "email": "priya@example.com"
            },
            {
                "id": "EMP003",
                "name": "Amit Kumar",
                "age": 32,
                "department": "Engineering",
                "position": "DevOps Engineer",
                "salary": 65000.0,
                "email": "amit@example.com"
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
            "maya@example.com"
        ]

        with patch("builtins.input", side_effect=inputs):
            with redirect_stdout(StringIO()):
                main.add_employee(self.employees)

        self.assertEqual(len(self.employees), 4)
        self.assertEqual(self.employees[-1]["id"], "EMP004")
        self.assertEqual(self.employees[-1]["name"], "Maya Chen")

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
            "maya@example.com"
        ]

        output = StringIO()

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
            ""
        ]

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
    # TEST 6: DELETE EMPLOYEE
    # ======================================

    def test_delete_employee(self):

        inputs = ["EMP002", "yes"]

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
    # TEST 7: CANCEL EMPLOYEE DELETION
    # ======================================

    def test_cancel_employee_deletion(self):

        inputs = ["EMP001", "no"]

        with patch("builtins.input", side_effect=inputs):
            with redirect_stdout(StringIO()):
                main.delete_employee(self.employees)

        self.assertEqual(len(self.employees), 3)

    # ======================================
    # TEST 8: FILTER EMPLOYEES
    # ======================================

    def test_filter_employees(self):

        inputs = [
            "",
            "Engineering",
            "",
            "",
            "",
            "40000",
            "50000"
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
    # TEST 9: AGE INPUT VALIDATION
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
    # TEST 10: EMAIL VALIDATION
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


# ==========================================
# RUN TESTS
# ==========================================

if __name__ == "__main__":

    unittest.main()
