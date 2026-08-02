from abc import ABC, abstractmethod


class INotification(ABC):
    @abstractmethod
    def get_content(self) -> str:
        pass


class SimpleNotification(INotification):
    def __init__(self, msg: str):
        self.text = msg

    def get_content(self) -> str:
        return self.text


class INotificationDecorator(INotification, ABC):
    def __init__(self, notification: INotification):
        self.notification = notification


class TimestampDecorator(INotificationDecorator):
    def get_content(self) -> str:
        return "[2025-04-13 14:22:00] " + self.notification.get_content()


class SignatureDecorator(INotificationDecorator):
    def __init__(self, notification: INotification, signature: str):
        super().__init__(notification)
        self.signature = signature

    def get_content(self) -> str:
        return self.notification.get_content() + f"\n-- {self.signature}\n\n"


class IObserver(ABC):
    @abstractmethod
    def update(self) -> None:
        pass


class IObservable(ABC):
    @abstractmethod
    def add_observer(self, observer: IObserver) -> None:
        pass

    @abstractmethod
    def remove_observer(self, observer: IObserver) -> None:
        pass

    @abstractmethod
    def notify_observers(self) -> None:
        pass


class NotificationObservable(IObservable):
    def __init__(self):
        self.observers: list[IObserver] = []
        self.current_notification: INotification | None = None

    def add_observer(self, observer: IObserver) -> None:
        self.observers.append(observer)

    def remove_observer(self, observer: IObserver) -> None:
        self.observers.remove(observer)

    def notify_observers(self) -> None:
        for observer in self.observers:
            observer.update()

    def set_notification(self, notification: INotification) -> None:
        self.current_notification = notification
        self.notify_observers()

    def get_notification(self) -> INotification | None:
        return self.current_notification

    def get_notification_content(self) -> str:
        return self.current_notification.get_content()


class NotificationService:
    _instance = None

    def __init__(self):
        self.observable = NotificationObservable()
        self.notifications: list[INotification] = []

    @classmethod
    def get_instance(cls) -> "NotificationService":
        if cls._instance is None:
            cls._instance = NotificationService()
        return cls._instance

    def get_observable(self) -> NotificationObservable:
        return self.observable

    def send_notification(self, notification: INotification) -> None:
        self.notifications.append(notification)
        self.observable.set_notification(notification)


class Logger(IObserver):
    def __init__(self, notification_observable: NotificationObservable | None = None):
        if notification_observable is None:
            self.notification_observable = NotificationService.get_instance().get_observable()
            self.notification_observable.add_observer(self)
        else:
            notification_observable.add_observer(self)
            self.notification_observable = notification_observable

    def update(self) -> None:
        print(
            "Logging New Notification : \n"
            + self.notification_observable.get_notification_content()
        )


class INotificationStrategy(ABC):
    @abstractmethod
    def send_notification(self, content: str) -> None:
        pass


class EmailStrategy(INotificationStrategy):
    def __init__(self, email_id: str):
        self.email_id = email_id

    def send_notification(self, content: str) -> None:
        print(f"Sending email Notification to: {self.email_id}\n{content}")


class SMSStrategy(INotificationStrategy):
    def __init__(self, mobile_number: str):
        self.mobile_number = mobile_number

    def send_notification(self, content: str) -> None:
        print(f"Sending SMS Notification to: {self.mobile_number}\n{content}")


class PopUpStrategy(INotificationStrategy):
    def send_notification(self, content: str) -> None:
        print(f"Sending Popup Notification: \n{content}")


class NotificationEngine(IObserver):
    def __init__(self, notification_observable: NotificationObservable | None = None):
        if notification_observable is None:
            self.notification_observable = NotificationService.get_instance().get_observable()
            self.notification_observable.add_observer(self)
        else:
            self.notification_observable = notification_observable
        self.notification_strategies: list[INotificationStrategy] = []

    def add_notification_strategy(self, strategy: INotificationStrategy) -> None:
        self.notification_strategies.append(strategy)

    def update(self) -> None:
        notification_content = self.notification_observable.get_notification_content()
        for strategy in self.notification_strategies:
            strategy.send_notification(notification_content)


def main() -> None:
    notification_service = NotificationService.get_instance()

    Logger()

    notification_engine = NotificationEngine()

    notification_engine.add_notification_strategy(
        EmailStrategy("random.person@gmail.com")
    )
    notification_engine.add_notification_strategy(SMSStrategy("+91 9876543210"))
    notification_engine.add_notification_strategy(PopUpStrategy())

    notification: INotification = SimpleNotification("Your order has been shipped!")
    notification = TimestampDecorator(notification)
    notification = SignatureDecorator(notification, "Customer Care")

    notification_service.send_notification(notification)


if __name__ == "__main__":
    main()
