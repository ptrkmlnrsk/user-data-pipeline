from typing import Any

import pytest
from pydantic import ValidationError

from models.post import PostResponse
from models.user import Geo, UserResponse
from validation.validators import (
    detect_user_duplicates,
    split_valid_and_invalid_data,
    transform_data,
)


@pytest.mark.parametrize(
    "lat, lng", [(90, 180), (-90, -180), (0, 0), (52.2297, 21.0122)]
)  # warto to dodawac i podawać tutaj w wartosic brzegowe np gdy cos nie dziala
def test_geo_valid_coordinates(lat, lng):
    geo = Geo(lat=lat, lng=lng)

    assert geo.lat == lat
    assert geo.lng == lng


@pytest.mark.parametrize(
    "lat, lng", [(91, 0), (-91, 0), (0, 181), (0, -181), (100, 200)]
)  # warto to dodawac i podawać tutaj w wartosic brzegowe np gdy cos nie dziala
def test_geo_invalid_coordinates(lat, lng):
    with pytest.raises(ValidationError):
        Geo(lat=lat, lng=lng)


def test_geo_invalid_lat_greater_than():
    with pytest.raises(ValidationError) as exc_info:
        Geo(lat=91, lng=100)

    errors = exc_info.value.errors()

    assert errors[0]["loc"] == ("lat",)
    assert errors[0]["type"] == ("less_than_equal")


def test_accept_coordinates_as_strings(valid_user_data: dict[str, Any]):
    raw_data = [valid_user_data]
    valid_data, invalid_data = split_valid_and_invalid_data(
        raw_data=raw_data, data_model=UserResponse
    )

    assert valid_data[0].address.geo.lat == -37.3159
    assert valid_data[0].address.geo.lng == 81.1496
    assert isinstance(valid_data[0].address.geo.lat, float)
    assert isinstance(valid_data[0].address.geo.lng, float)


def test_validate_users_data(valid_user_data: dict[str, Any]):  # test integracyjny
    raw_data = [valid_user_data]

    valid_data, invalid_data = split_valid_and_invalid_data(
        raw_data=raw_data, data_model=UserResponse
    )

    assert invalid_data == []
    assert isinstance(valid_data[0], UserResponse)
    assert valid_data[0].id == 1


def test_validate_incomplete_users_data(valid_user_data: dict[str, Any]):
    del valid_user_data["id"]
    raw_data = [valid_user_data]
    print(raw_data)
    # with pytest.raises(ValidationError) as exc_info:
    result = split_valid_and_invalid_data(raw_data, data_model=UserResponse)
    print(result[1])
    # errors = exc_info.value.errors()
    # assert len(result[]) == 1
    # assert errors[0]["loc"] == (0, "id")


def test_reject_post_user_id_as_string(valid_post_data: list[dict[str, Any]]):
    valid_post_data[0]["userId"] = "1"
    posts_raw = valid_post_data

    valid_data, invalid_data = split_valid_and_invalid_data(
        posts_raw, data_model=PostResponse
    )

    assert len(invalid_data) == 1
    assert len(valid_data) == 0
    assert invalid_data[0]["errors"][0].get("type") == "model_type"


def test_reject_post_id_as_string(valid_post_data: list[dict[str, Any]]):
    valid_post_data[0]["id"] = "1"
    posts_raw = valid_post_data

    valid_data, invalid_data = split_valid_and_invalid_data(
        posts_raw, data_model=PostResponse
    )

    assert len(invalid_data) == 1
    assert len(valid_data) == 0
    assert invalid_data[0]["errors"][0].get("type") == "model_type"


def test_split_valid_and_invalid_post_data(valid_post_data, invalid_post_data):
    raw_data = [valid_post_data[0], invalid_post_data, valid_post_data[1]]

    valid_data, invalid_data = split_valid_and_invalid_data(
        raw_data=raw_data, data_model=PostResponse
    )

    assert isinstance(valid_data, list)
    assert isinstance(invalid_data, list)
    assert valid_data[0].userId == 1
    assert len(valid_data) > 0
    assert len(invalid_data) == 1

    errors = invalid_data[0]["errors"]
    assert invalid_data[0]["record"].get("userId") == "1"
    assert len(errors) == 2

    assert {(error["loc"], error["type"]) for error in errors} == {
        (("title",), "string_type"),
        (("body",), "string_type"),
    }


def test_normalizes_raw_input(valid_post_data: list[dict[str, Any]]):
    raw_post = valid_post_data[0]
    raw_post["title"] = "  Wrong title  "
    post = PostResponse.model_validate(raw_post)

    assert post.title == "Wrong title"
    assert raw_post["title"] == "  Wrong title  "


def test_detect_duplicated_users(duplicated_raw_user_data: list[dict[str, Any]]):
    users = [UserResponse.model_validate(row) for row in duplicated_raw_user_data]

    unique_users, rejected = detect_user_duplicates(users, invalid_data=[])

    assert [user.id for user in unique_users] == [1, 10]
    assert len(rejected) == 1
    assert rejected[0]["errors"][0]["type"] == "duplicate_id"


def test_transform_data(duplicated_raw_user_data):
    unique_records, duplicated_records = transform_data(
        users_raw=duplicated_raw_user_data, posts_raw=[]
    )

    assert len(unique_records) == 2
    assert len(duplicated_records) == 1


def test_transform_data_rejects_duplicate_posts(duplicated_valid_post_data):
    _, _, unique_posts, rejected_posts = transform_data(
        users_raw=[],
        posts_raw=duplicated_valid_post_data,
    )

    assert [post.id for post in unique_posts] == [1]
    assert len(rejected_posts) == 1
    assert rejected_posts[0]["errors"][0]["type"] == "duplicate_id"
