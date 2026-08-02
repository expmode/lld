from abc import ABC, abstractmethod


class IMediator(ABC):
    @abstractmethod
    def register_colleague(self, colleague: "Colleague") -> None:
        pass

    @abstractmethod
    def send(self, from_name: str, msg: str) -> None:
        pass

    @abstractmethod
    def send_private(self, from_name: str, to: str, msg: str) -> None:
        pass


class Colleague(ABC):
    def __init__(self, mediator: IMediator) -> None:
        self.mediator = mediator
        mediator.register_colleague(self)

    @abstractmethod
    def get_name(self) -> str:
        pass

    @abstractmethod
    def send(self, msg: str) -> None:
        pass

    @abstractmethod
    def send_private(self, to: str, msg: str) -> None:
        pass

    @abstractmethod
    def receive(self, from_name: str, msg: str) -> None:
        pass


class Pair:
    def __init__(self, first, second) -> None:
        self.first = first
        self.second = second


class ChatMediator(IMediator):
    def __init__(self) -> None:
        self.colleagues: list[Colleague] = []
        self.mutes: list[Pair] = []

    def register_colleague(self, colleague: Colleague) -> None:
        self.colleagues.append(colleague)

    def mute(self, who: str, whom: str) -> None:
        self.mutes.append(Pair(who, whom))

    def send(self, from_name: str, msg: str) -> None:
        print(f"[{from_name} broadcasts]: {msg}")
        for colleague in self.colleagues:
            if colleague.get_name() == from_name:
                continue

            is_muted = False
            for mute_pair in self.mutes:
                if from_name == mute_pair.second and colleague.get_name() == mute_pair.first:
                    is_muted = True
                    break
            if not is_muted:
                colleague.receive(from_name, msg)

    def send_private(self, from_name: str, to: str, msg: str) -> None:
        print(f"[{from_name}→{to}]: {msg}")
        for colleague in self.colleagues:
            if colleague.get_name() == to:
                for mute_pair in self.mutes:
                    if from_name == mute_pair.second and to == mute_pair.first:
                        print("\n[Message is muted]\n")
                        return
                colleague.receive(from_name, msg)
                return
        print(f'[Mediator] User "{to}" not found]')


class User(Colleague):
    def __init__(self, name: str, mediator: IMediator) -> None:
        self.name = name
        super().__init__(mediator)

    def get_name(self) -> str:
        return self.name

    def send(self, msg: str) -> None:
        self.mediator.send(self.name, msg)

    def send_private(self, to: str, msg: str) -> None:
        self.mediator.send_private(self.name, to, msg)

    def receive(self, from_name: str, msg: str) -> None:
        print(f"    {self.name} got from {from_name}: {msg}")


if __name__ == "__main__":
    chat_room = ChatMediator()

    user1 = User("Rohan", chat_room)
    user2 = User("Neha", chat_room)
    user3 = User("Mohan", chat_room)

    chat_room.mute("Rohan", "Mohan")

    user1.send("Hello Everyone!")
    user3.send_private("Neha", "Hey Neha!")
