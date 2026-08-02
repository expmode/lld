class ThreadSafeEagerSingleton:
    def __init__(self) -> None:
        print("Singleton Constructor Called!")

    @classmethod
    def get_instance(cls) -> "ThreadSafeEagerSingleton":
        return cls._instance


ThreadSafeEagerSingleton._instance = ThreadSafeEagerSingleton()


if __name__ == "__main__":
    s1 = ThreadSafeEagerSingleton.get_instance()
    s2 = ThreadSafeEagerSingleton.get_instance()

    print(s1 is s2)
