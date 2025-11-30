from Design_Pattern.Factory.idatabase import IDatabase


class SqlServerDatabase(IDatabase):
    """
    Concrete implementation of IDatabase for SQL Server.
    """
    def connect(self) -> None:
        print("Connecting to SQL Server database...")

    def execute_query(self, query: str) -> None:
        print(f"Executing query in SQL Server database: {query}")