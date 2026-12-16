
from django.test import TestCase
from .models import Employee


class EmployeeModelTest(TestCase):

    def setUp(self):
        self.employee = Employee.objects.create(
            name="Aakuu",
            email="akuujgtap@gmail.com",
            department="IT",
            salary=30000
        )

    def test_employee_creation(self):
        self.assertEqual(self.employee.name, "Aakuu")

    def test_employee_email(self):
        self.assertEqual(
            self.employee.email,
            "akuujgtap@gmail.com"
        )

    def test_employee_department(self):
        self.assertEqual(self.employee.department, "IT")

    def test_employee_salary(self):
        self.assertEqual(self.employee.salary, 30000)
