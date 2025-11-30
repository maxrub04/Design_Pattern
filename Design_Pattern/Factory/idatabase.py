from abc import ABC, abstractmethod

class IDatabase(ABC):
    """
    Interface defining the contract for database operations.
    """

    @abstractmethod
    def connect(self) -> None:
        """
        Abstract method to establish a connection to the database.
        """
        pass

    @abstractmethod
    def execute_query(self, query: str) -> None:
        """
        Abstract method to execute a specific query.
        """
        pass