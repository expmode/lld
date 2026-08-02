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

    class HttpRequestBuilder:
        def __init__(self) -> None:
            self.req = HttpRequest()

        def with_url(self, url: str) -> "HttpRequest.HttpRequestBuilder":
            self.req.url = url
            return self

        def with_method(self, method: str) -> "HttpRequest.HttpRequestBuilder":
            self.req.method = method
            return self

        def with_header(self, key: str, value: str) -> "HttpRequest.HttpRequestBuilder":
            self.req.headers[key] = value
            return self

        def with_query_params(self, key: str, value: str) -> "HttpRequest.HttpRequestBuilder":
            self.req.query_params[key] = value
            return self

        def with_body(self, body: str) -> "HttpRequest.HttpRequestBuilder":
            self.req.body = body
            return self

        def with_timeout(self, timeout: int) -> "HttpRequest.HttpRequestBuilder":
            self.req.timeout = timeout
            return self

        def build(self) -> HttpRequest:
            if not self.req.url:
                raise RuntimeError("URL cannot be empty")
            return self.req


if __name__ == "__main__":
    request = (
        HttpRequest.HttpRequestBuilder()
        .with_url("https://api.example2.com")
        .with_method("POST")
        .with_header("Content-Type", "application/json")
        .with_header("Accept", "application/json")
        .with_query_params("key", "12345")
        .with_body('{"name": "Aditya"}')
        .with_timeout(60)
        .build()
    )

    request.execute()
