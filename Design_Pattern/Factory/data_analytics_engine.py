class DataAnalyticsEngine:
    def __init__(self, database):
        """
        Initializes the engine with a database dependency.
        """
        self._database = database

    def process_data(self, query: str):
        """
        Connects to the database and executes the query.
        """
        self._database.connect()
        self._database.execute_query(query)