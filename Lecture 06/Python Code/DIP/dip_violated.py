class MySQLDatabase:
    def save_to_sql(self, data: str) -> None:
        print(f"Executing SQL Query: INSERT INTO users VALUES('{data}');")


class MongoDBDatabase:
    def save_to_mongo(self, data: str) -> None:
        print(f"Executing MongoDB Function: db.users.insert({{name: '{data}'}})")


class UserService:
    def __init__(self) -> None:
        self.sql_db = MySQLDatabase()
        self.mongo_db = MongoDBDatabase()

    def store_user_to_sql(self, user: str) -> None:
        self.sql_db.save_to_sql(user)

    def store_user_to_mongo(self, user: str) -> None:
        self.mongo_db.save_to_mongo(user)


if __name__ == "__main__":
    service = UserService()
    service.store_user_to_sql("Aditya")
    service.store_user_to_mongo("Rohit")
