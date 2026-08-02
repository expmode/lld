class DatabaseMemento:
    def __init__(self, db_data: dict[str, str]) -> None:
        self.data = dict(db_data)

    def get_state(self) -> dict[str, str]:
        return self.data


class Database:
    def __init__(self) -> None:
        self.records: dict[str, str] = {}

    def insert(self, key: str, value: str) -> None:
        self.records[key] = value
        print(f"Inserted: {key} = {value}")

    def update(self, key: str, value: str) -> None:
        if key in self.records:
            self.records[key] = value
            print(f"Updated: {key} = {value}")
        else:
            print(f"Key not found for update: {key}")

    def remove(self, key: str) -> None:
        if key in self.records:
            del self.records[key]
            print(f"Deleted: {key}")
        else:
            print(f"Key not found for deletion: {key}")

    def create_memento(self) -> DatabaseMemento:
        print("Creating database backup...")
        return DatabaseMemento(self.records)

    def restore_from_memento(self, memento: DatabaseMemento) -> None:
        self.records = dict(memento.get_state())
        print("Database restored from backup!")

    def display_records(self) -> None:
        print("\n--- Current Database State ---")
        if not self.records:
            print("Database is empty")
        else:
            for key, value in self.records.items():
                print(f"{key} = {value}")
        print("-----------------------------\n")


class TransactionManager:
    def __init__(self) -> None:
        self.backup: DatabaseMemento | None = None

    def begin_transaction(self, db: Database) -> None:
        print("=== BEGIN TRANSACTION ===")
        self.backup = db.create_memento()

    def commit_transaction(self) -> None:
        print("=== COMMIT TRANSACTION ===")
        if self.backup is not None:
            self.backup = None
        print("Transaction committed successfully!")

    def rollback_transaction(self, db: Database) -> None:
        print("=== ROLLBACK TRANSACTION ===")
        if self.backup is not None:
            db.restore_from_memento(self.backup)
            self.backup = None
            print("Transaction rolled back!")
        else:
            print("No backup available for rollback!")


if __name__ == "__main__":
    db = Database()
    tx_manager = TransactionManager()

    tx_manager.begin_transaction(db)
    db.insert("user1", "Aditya")
    db.insert("user2", "Rohit")
    tx_manager.commit_transaction()

    db.display_records()

    tx_manager.begin_transaction(db)
    db.insert("user3", "Saurav")
    db.insert("user4", "Manish")

    db.display_records()

    print("ERROR: Something went wrong during transaction!")
    tx_manager.rollback_transaction(db)

    db.display_records()
