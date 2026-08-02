class HttpRequest:
    def __init__(
        self,
        url: str,
        method: str | None = None,
        timeout: int | None = None,
        headers: dict[str, str] | None = None,
        query_params: dict[str, str] | None = None,
        body: str | None = None,
    ) -> None:
        self.url = url
        self.method = method if method is not None else "GET"
        self.timeout = timeout if timeout is not None else 30
        self.headers = headers if headers is not None else {}
        self.query_params = query_params if query_params is not None else {}
        self.body = body

    def set_url(self, url: str) -> None:
        self.url = url

    def set_method(self, method: str) -> None:
        self.method = method

    def add_header(self, key: str, value: str) -> None:
        self.headers[key] = value

    def add_query_param(self, key: str, value: str) -> None:
        self.query_params[key] = value

    def set_body(self, body: str) -> None:
        self.body = body

    def set_timeout(self, timeout: int) -> None:
        self.timeout = timeout

    def execute(self) -> None:
        print(f"Executing {self.method} request to {self.url}")

        if self.query_params:
            print("Query Parameters:")
            for key, value in self.query_params.items():
                print(f"  {key}={value}")

        print("Headers:")
        for key, value in self.headers.items():
            print(f"  {key}: {value}")

        if self.body is not None and self.body:
            print(f"Body: {self.body}")

        print(f"Timeout: {self.timeout} seconds")
        print("Request executed successfully!")


if __name__ == "__main__":
    request1 = HttpRequest("https://api.example.com")
    request2 = HttpRequest("https://api.example.com", "POST")
    request3 = HttpRequest("https://api.example.com", "PUT", 60)

    request4 = HttpRequest("https://api.example.com")
    request4.set_method("POST")
    request4.add_header("Content-Type", "application/json")
    request4.add_query_param("key", "12345")
    request4.set_body('{"name": "Aditya"}')
    request4.set_timeout(60)

    request4.execute()
