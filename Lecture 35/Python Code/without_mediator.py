class User:
    def __init__(self, name: str) -> None:
        self.name = name
        self.peers: list["User"] = []
        self.muted_users: list[str] = []

    def add_peer(self, user: "User") -> None:
        self.peers.append(user)

    def mute(self, user_to_mute: str) -> None:
        self.muted_users.append(user_to_mute)

    def send(self, msg: str) -> None:
        print(f"[{self.name} broadcasts]: {msg}")
        for peer in self.peers:
            if not peer.is_muted(self.name):
                peer.receive(self.name, msg)

    def is_muted(self, user_name: str) -> bool:
        return user_name in self.muted_users

    def send_to(self, target: "User", msg: str) -> None:
        print(f"[{self.name}→{target.name}]: {msg}")
        if not target.is_muted(self.name):
            target.receive(self.name, msg)

    def receive(self, from_name: str, msg: str) -> None:
        print(f"    {self.name} got from {from_name}: {msg}")


if __name__ == "__main__":
    user1 = User("Rohan")
    user2 = User("Neha")
    user3 = User("Mohan")

    user1.add_peer(user2)
    user2.add_peer(user1)

    user1.add_peer(user3)
    user3.add_peer(user1)

    user2.add_peer(user3)
    user3.add_peer(user2)

    user1.mute("Mohan")

    user1.send("Hello everyone!")
    user3.send_to(user2, "Hey Neha!")
