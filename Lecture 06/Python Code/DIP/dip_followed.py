from abc import ABC, abstractmethod


class Database(ABC):
    @abstractmethod
    def save(self, data: str) -> None:
        pass


class MySQLDatabase(Database):
    def save(self, data: str) -> None:
        print(f"Executing SQL Query: INSERT INTO users VALUES('{data}');")


class MongoDBDatabase(Database):
    def save(self, data: str) -> None:
        print(f"Executing MongoDB Function: db.users.insert({{name: '{data}'}})")


class UserService:
    def __init__(self, database: Database) -> None:
        self.db = database

    def store_user(self, user: str) -> None:
        self.db.save(user)


if __name__ == "__main__":
    mysql = MySQLDatabase()
    mongodb = MongoDBDatabase()

    service1 = UserService(mysql)
    service1.store_user("Aditya")

    service2 = UserService(mongodb)
    service2.store_user("Rohit")
