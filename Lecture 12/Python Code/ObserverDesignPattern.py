from abc import ABC, abstractmethod


class ISubscriber(ABC):
    @abstractmethod
    def update(self) -> None:
        pass


class IChannel(ABC):
    @abstractmethod
    def subscribe(self, subscriber: ISubscriber) -> None:
        pass

    @abstractmethod
    def unsubscribe(self, subscriber: ISubscriber) -> None:
        pass

    @abstractmethod
    def notify_subscribers(self) -> None:
        pass


class Channel(IChannel):
    def __init__(self, name: str):
        self.name = name
        self.subscribers: list[ISubscriber] = []

    def subscribe(self, subscriber: ISubscriber) -> None:
        if subscriber not in self.subscribers:
            self.subscribers.append(subscriber)

    def unsubscribe(self, subscriber: ISubscriber) -> None:
        if subscriber in self.subscribers:
            self.subscribers.remove(subscriber)

    def notify_subscribers(self) -> None:
        for subscriber in self.subscribers:
            subscriber.update()

    def upload_video(self, title: str) -> None:
        self.latest_video = title
        print(f'\n[{self.name} uploaded "{title}"]')
        self.notify_subscribers()

    def get_video_data(self) -> str:
        return f"\nCheckout our new Video : {self.latest_video}\n"


class Subscriber(ISubscriber):
    def __init__(self, name: str, channel: Channel):
        self.name = name
        self.channel = channel

    def update(self) -> None:
        print(f"Hey {self.name},{self.channel.get_video_data()}")


def main() -> None:
    channel = Channel("CoderArmy")

    subs1 = Subscriber("Varun", channel)
    subs2 = Subscriber("Tarun", channel)

    channel.subscribe(subs1)
    channel.subscribe(subs2)

    channel.upload_video("Observer Pattern Tutorial")

    channel.unsubscribe(subs1)

    channel.upload_video("Decorator Pattern Tutorial")


if __name__ == "__main__":
    main()
