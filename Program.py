import time
from Design_Pattern.Adapter import itarget
from Design_Pattern.Adapter.employee_adapter import EmployeeAdapter
from Design_Pattern.Adapter.itarget import ITarget
from Design_Pattern.Factory.database_type import DatabaseType
from Design_Pattern.Factory.database_factory import DatabaseFactory
from Design_Pattern.Factory.data_analytics_engine import DataAnalyticsEngine
from Design_Pattern.Observer.observer import ConcreteObserver
from Design_Pattern.Observer.subject import Subject



def db_engines():
    """
    Demonstrates the Factory Method Pattern.
    """
    # 1. SQL Server
    sql_db = DatabaseFactory.create_database(DatabaseType.SQL_SERVER)
    sql_engine = DataAnalyticsEngine(sql_db)
    sql_engine.process_data("Query to process data for SQL Server")

    # 2. Oracle
    oracle_db = DatabaseFactory.create_database(DatabaseType.ORACLE)
    oracle_engine = DataAnalyticsEngine(oracle_db)
    oracle_engine.process_data("Query to process data for Oracle")


def employees_adapter_demo():
    """
    Demonstrates the Adapter Pattern.
    """
    employees_array = [
        ["101", "John", "SE", "10000"],
        ["102", "Smith", "SE", "20000"],
        ["103", "Dev", "SSE", "30000"],
        ["104", "Pam", "SE", "40000"],
        ["105", "Sara", "SSE", "50000"]
    ]

    print("HR system passes employee string array to Adapter\n")

    target: ITarget = EmployeeAdapter()
    target.process_company_salary(employees_array)


def observing_things():
    """
    Demonstrates the Observer Pattern.
    """
    red_mi = Subject("Red MI Mobile", 10000, "Out Of Stock")

    user1 = ConcreteObserver("Anurag",)
    user2 = ConcreteObserver("Pranaya",)
    user3 = ConcreteObserver("Priyanka",)

    user1.register(red_mi)
    user2.register(red_mi)
    user3.register(red_mi)

    time.sleep(1)

    print(f"Red MI Mobile current state : {red_mi.get_availability()}")
    print()

    time.sleep(1)

    user3.remove(red_mi)

    time.sleep(1)

    red_mi.set_availability("Available")


if __name__ == "__main__":
    db_engines()

    time.sleep(2)
    print()

    employees_adapter_demo()

    time.sleep(2)
    print()

    observing_things()