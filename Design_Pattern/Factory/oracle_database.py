
from Design_Pattern.Factory.idatabase import IDatabase

class OracleDatabase(IDatabase):
    """
    Concrete implementation of IDatabase for Oracle.
    """
    def connect(self) -> None:
        print("Connecting to Oracle database...")

    def execute_query(self, query: str) -> None:
        print(f"Executing query in Oracle database: {query}")