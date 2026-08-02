from http_request import HttpRequest
from http_request_director import HttpRequestDirector

if __name__ == "__main__":
    normal_request = (
        HttpRequest.HttpRequestBuilder()
        .with_url("https://api.example.com")
        .with_method("POST")
        .with_header("Content-Type", "application/json")
        .with_header("Accept", "application/json")
        .with_query_params("key", "12345")
        .with_body('{"name": "Aditya"}')
        .with_timeout(60)
        .build()
    )

    normal_request.execute()

    print("\n----------------------------\n")

    get_request = HttpRequestDirector.create_get_request("https://api.example.com/users")
    get_request.execute()

    print("\n----------------------------\n")

    post_request = HttpRequestDirector.create_json_post_request(
        "https://api.example.com/users",
        '{"name": "Aditya", "email": "aditya@example.com"}',
    )
    post_request.execute()
