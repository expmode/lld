import threading


class ThreadSafeDoubleLockingSingleton:
    _instance: "ThreadSafeDoubleLockingSingleton | None" = None
    _lock = threading.Lock()

    def __init__(self) -> None:
        print("Singleton Constructor Called!")

    @classmethod
    def get_instance(cls) -> "ThreadSafeDoubleLockingSingleton":
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = cls()
        return cls._instance


if __name__ == "__main__":
    s1 = ThreadSafeDoubleLockingSingleton.get_instance()
    s2 = ThreadSafeDoubleLockingSingleton.get_instance()

    print(s1 is s2)
