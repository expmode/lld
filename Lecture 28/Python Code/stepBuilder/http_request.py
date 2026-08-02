from abc import ABC, abstractmethod


class HttpRequest:
    def __init__(self) -> None:
        self.url: str | None = None
        self.method: str | None = None
        self.headers: dict[str, str] = {}
        self.query_params: dict[str, str] = {}
        self.body = ""
        self.timeout = 0

    def execute(self) -> None:
        print(f"Executing {self.method} request to {self.url}")

        if self.query_params:
            print("Query Parameters:")
            for key, value in self.query_params.items():
                print(f"  {key}={value}")

        print("Headers:")
        for key, value in self.headers.items():
            print(f"  {key}: {value}")

        if self.body:
            print(f"Body: {self.body}")

        print(f"Timeout: {self.timeout} seconds")
        print("Request executed successfully!")

    class UrlStep(ABC):
        @abstractmethod
        def with_url(self, url: str) -> "HttpRequest.MethodStep":
            pass

    class MethodStep(ABC):
        @abstractmethod
        def with_method(self, method: str) -> "HttpRequest.HeaderStep":
            pass

    class HeaderStep(ABC):
        @abstractmethod
        def with_header(self, key: str, value: str) -> "HttpRequest.OptionalStep":
            pass

    class OptionalStep(ABC):
        @abstractmethod
        def with_body(self, body: str) -> "HttpRequest.OptionalStep":
            pass

        @abstractmethod
        def with_timeout(self, timeout: int) -> "HttpRequest.OptionalStep":
            pass

        @abstractmethod
        def build(self) -> "HttpRequest":
            pass

    class HttpRequestStepBuilder(UrlStep, MethodStep, HeaderStep, OptionalStep):
        def __init__(self) -> None:
            self.req = HttpRequest()

        def with_url(self, url: str) -> MethodStep:
            self.req.url = url
            return self

        def with_method(self, method: str) -> HeaderStep:
            self.req.method = method
            return self

        def with_header(self, key: str, value: str) -> OptionalStep:
            self.req.headers[key] = value
            return self

        def with_body(self, body: str) -> OptionalStep:
            self.req.body = body
            return self

        def with_timeout(self, timeout: int) -> OptionalStep:
            self.req.timeout = timeout
            return self

        def build(self) -> HttpRequest:
            if not self.req.url:
                raise RuntimeError("URL cannot be empty")
            return self.req

        @staticmethod
        def get_builder() -> UrlStep:
            return HttpRequest.HttpRequestStepBuilder()


if __name__ == "__main__":
    step_request = (
        HttpRequest.HttpRequestStepBuilder.get_builder()
        .with_url("https://api.example.com/products")
        .with_method("POST")
        .with_header("Content-Type", "application/json")
        .with_body('{"product": "Laptop", "price": 49999}')
        .with_timeout(45)
        .build()
    )

    step_request.execute()
