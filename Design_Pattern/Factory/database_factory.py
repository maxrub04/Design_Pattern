from Design_Pattern.Factory.database_type import DatabaseType
from Design_Pattern.Factory.oracle_database import OracleDatabase
from Design_Pattern.Factory.sql_server_database import SqlServerDatabase
from Design_Pattern.Factory.idatabase import IDatabase


class DatabaseFactory:
    """
    Factory class to create database instances based on type.
    """
    @staticmethod
    def create_database(db_type: DatabaseType) -> IDatabase:
        if db_type == DatabaseType.SQL_SERVER:
            return SqlServerDatabase()
        elif db_type == DatabaseType.ORACLE:
            return OracleDatabase()
        else:
            raise ValueError("Invalid Database Type")

