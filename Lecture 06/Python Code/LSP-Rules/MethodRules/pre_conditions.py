class User:
    def set_password(self, password: str) -> None:
        if len(password) < 8:
            raise ValueError("Password must be at least 8 characters long!")
        print("Password set successfully")


class AdminUser(User):
    def set_password(self, password: str) -> None:
        if len(password) < 6:
            raise ValueError("Password must be at least 6 characters long!")
        print("Password set successfully")


if __name__ == "__main__":
    user: User = AdminUser()
    user.set_password("Admin1")
