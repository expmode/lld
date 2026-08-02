from http_request import HttpRequest


class HttpRequestDirector:
    @staticmethod
    def create_get_request(url: str) -> HttpRequest:
        return HttpRequest.HttpRequestBuilder().with_url(url).with_method("GET").build()

    @staticmethod
    def create_json_post_request(url: str, json_body: str) -> HttpRequest:
        return (
            HttpRequest.HttpRequestBuilder()
            .with_url(url)
            .with_method("POST")
            .with_header("Content-Type", "application/json")
            .with_header("Accept", "application/json")
            .with_body(json_body)
            .build()
        )
