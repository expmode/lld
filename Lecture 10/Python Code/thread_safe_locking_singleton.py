import threading


class ThreadSafeLockingSingleton:
    _instance: "ThreadSafeLockingSingleton | None" = None
    _lock = threading.Lock()

    def __init__(self) -> None:
        print("Singleton Constructor Called!")

    @classmethod
    def get_instance(cls) -> "ThreadSafeLockingSingleton":
        with cls._lock:
            if cls._instance is None:
                cls._instance = cls()
            return cls._instance


if __name__ == "__main__":
    s1 = ThreadSafeLockingSingleton.get_instance()
    s2 = ThreadSafeLockingSingleton.get_instance()

    print(s1 is s2)
