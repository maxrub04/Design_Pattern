from typing import List

from Design_Pattern.Adapter.billing_system import BillingSystem
from Design_Pattern.Adapter.employee import Employee
from Design_Pattern.Adapter.itarget import ITarget


class EmployeeAdapter(ITarget):
    """
    Adapter class that makes the BillingSystem compatible with the HR system's string array.
    """

    def __init__(self):
        self.billing_system = BillingSystem()

    def process_company_salary(self, employees_array: List[List[str]]) -> None:
        employee_list = []

        for row in employees_array:
            emp_id = int(row[0])
            name = row[1]
            designation = row[2]
            salary = float(row[3])

            employee_list.append(Employee(emp_id, name, designation, salary))

        print("Adapter converted Array to List of Employees.")
        self.billing_system.process_salary(employee_list)