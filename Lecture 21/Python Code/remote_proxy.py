from abc import ABC, abstractmethod


class IDataService(ABC):
    @abstractmethod
    def fetch_data(self) -> str:
        pass


class RealDataService(IDataService):
    def __init__(self) -> None:
        print("[RealDataService] Initialized (simulating remote setup)")

    def fetch_data(self) -> str:
        return "[RealDataService] Data from server"


class DataServiceProxy(IDataService):
    def __init__(self) -> None:
        self.real_service = RealDataService()

    def fetch_data(self) -> str:
        print("[DataServiceProxy] Connecting to remote service...")
        return self.real_service.fetch_data()


if __name__ == "__main__":
    data_service = DataServiceProxy()
    data_service.fetch_data()
