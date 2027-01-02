from typing import Any

import pytest


@pytest.fixture(
    autouse=False
)  # autouse automatycznie uruchamia sie dla wsyzstkich testow
# True jest dobre do Mockowania API
def valid_user_data() -> dict[str, Any]:
    """Fixture with valid user data."""
    return {
        "id": 1,
        "name": "Leanne Graham",
        "username": "Bret",
        "email": "Sincere@april.biz",
        "address": {
            "street": "Kulas Light",
            "suite": "Apt. 556",
            "city": "Gwenbofrough",
            "zipcode": "92998-3874",
            "geo": {"lat": "-37.3159", "lng": "81.1496"},
        },
        "phone": "1-770-736-8031 x56442",
        "website": "hildegard.org",
        "company": {
            "name": "Romaguera-Crona",
            "catchPhrase": "Multi-layered client-server neural-net",
            "bs": "harness real-time e-markets",
        },
    }


@pytest.fixture(autouse=False)
def duplicated_raw_user_data() -> list[dict[str, Any]]:
    return [
        {
            "id": 1,
            "name": "Leanne Graham",
            "username": "Bret",
            "email": "Sincere@april.biz",
            "address": {
                "street": "Kulas Light",
                "suite": "Apt. 556",
                "city": "Gwenbofrough",
                "zipcode": "92998-3874",
                "geo": {"lat": "-37.3159", "lng": "81.1496"},
            },
            "phone": "1-770-736-8031 x56442",
            "website": "hildegard.org",
            "company": {
                "name": "Romaguera-Crona",
                "catchPhrase": "Multi-layered client-server neural-net",
                "bs": "harness real-time e-markets",
            },
        },
        {
            "id": 1,
            "name": "Leanne Graham",
            "username": "Bret",
            "email": "Sincere@april.biz",
            "address": {
                "street": "Kulas Light",
                "suite": "Apt. 556",
                "city": "Gwenbofrough",
                "zipcode": "92998-3874",
                "geo": {"lat": "-37.3159", "lng": "81.1496"},
            },
            "phone": "1-770-736-8031 x56442",
            "website": "hildegard.org",
            "company": {
                "name": "Romaguera-Crona",
                "catchPhrase": "Multi-layered client-server neural-net",
                "bs": "harness real-time e-markets",
            },
        },
        {
            "id": 10,
            "name": "Clementina DuBuque",
            "username": "Moriah.Stanton",
            "email": "Rey.Padberg@karina.biz",
            "address": {
                "street": "Kattie Turnpike",
                "suite": "Suite 198",
                "city": "Lebsackbury",
                "zipcode": "31428-2261",
                "geo": {"lat": "-38.2386", "lng": "57.2232"},
            },
            "phone": "024-648-3804",
            "website": "ambrose.net",
            "company": {
                "name": "Hoeger LLC",
                "catchPhrase": "Centralized empowering task-force",
                "bs": "target end-to-end models",
            },
        },
    ]


@pytest.fixture(autouse=False)
def valid_post_data() -> list[dict[str, Any]]:
    return [
        {
            "userId": 1,
            "id": 1,
            "title": "Egroeg Aggin Dyolf",
            "body": "Invictus exerum ab intio",
        },
        {
            "userId": 1,
            "id": 2,
            "title": "qui est esse",
            "body": "est rerum tempore vitae\nsequi sint nihil reprehenderit dolor beatae ea dolores neque\nfugiat blanditiis voluptate porro vel nihil molestiae ut reiciendis\nqui aperiam non debitis possimus qui neque nisi nulla",
        },
    ]


@pytest.fixture(autouse=False)
def duplicated_valid_post_data() -> list[dict[str, Any]]:
    return [
        {
            "userId": 1,
            "id": 1,
            "title": "Egroeg Aggin Dyolf",
            "body": "Invictus exerum ab intio",
        },
        {
            "userId": 1,
            "id": 1,
            "title": "Egroeg Aggin Dyolf",
            "body": "Invictus exerum ab intio",
        },
    ]


@pytest.fixture(autouse=False)
def invalid_post_data() -> dict[str, Any]:
    return {
        "userId": "1",
        "id": 1,
        "title": 5,
        "body": {},
    }


@pytest.fixture(autouse=False)
def duplicated_post_data() -> list[dict[str, Any]]:
    return [
        {
            "userId": 1,
            "id": 2,
            "title": "qui est esse",
            "body": "est rerum tempore vitae\nsequi sint nihil reprehenderit",
        },
        {
            "userId": 1,
            "id": 2,
            "title": "qui est esse",
            "body": "est rerum tempore vitae\nsequi sint nihil reprehenderit",
        },
    ]


# pytest hooks
def pytest_runtest_setup(item):
    print(f"Preparing test {item.name}")
    # fazy ktore moge wykonac przed testami
    # tworzenie kluczy, autoryzacje uzytkownika, cos co nie jest testem


def pytest_runtest_teardown(item):
    print(f"Finishing test {item.name}")


def pytest_runtest_makereport(item, call):
    if call.when == "call":
        if call.excinfo is not None:
            print(f"Test failed {item.name}")
        else:
            print(f"Test passed {item.name}")
            # tutaj logger z poziomu CI/CD


def pytest_configure(config):
    config.addinivalue_line(
        "markers",
        "slow: marks tests as slow",
    )
