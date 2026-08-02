from abc import ABC, abstractmethod


class IDocumentReader(ABC):
    @abstractmethod
    def unlock_pdf(self, file_path: str, password: str) -> None:
        pass


class RealDocumentReader(IDocumentReader):
    def unlock_pdf(self, file_path: str, password: str) -> None:
        print(f"[RealDocumentReader] Unlocking PDF at: {file_path}")
        print(f"[RealDocumentReader] PDF unlocked successfully with password: {password}")
        print("[RealDocumentReader] Displaying PDF content...")


class User:
    def __init__(self, name: str, is_premium: bool) -> None:
        self.name = name
        self.premium_membership = is_premium


class DocumentProxy(IDocumentReader):
    def __init__(self, user: User) -> None:
        self.real_reader = RealDocumentReader()
        self.user = user

    def unlock_pdf(self, file_path: str, password: str) -> None:
        if not self.user.premium_membership:
            print("[DocumentProxy] Access denied. Only premium members can unlock PDFs.")
            return
        self.real_reader.unlock_pdf(file_path, password)


if __name__ == "__main__":
    user1 = User("Rohan", False)
    user2 = User("Rashmi", True)

    print("== Rohan (Non-Premium) tries to unlock PDF ==")
    doc_reader = DocumentProxy(user1)
    doc_reader.unlock_pdf("protected_document.pdf", "secret123")

    print("\n== Rashmi (Premium) unlocks PDF ==")
    doc_reader = DocumentProxy(user2)
    doc_reader.unlock_pdf("protected_document.pdf", "secret123")
