from typing import List

from Design_Pattern.Adapter.employee import Employee


class BillingSystem:
    def process_salary(self, employees: List['Employee']):
        """
        Iterates through the employee list and simulates salary processing.
        """
        for employee in employees:
            print(f"Rs.{employee.salary} Salary Credited to {employee.name} Account")
