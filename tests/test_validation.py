from typing import Any

import pytest
from pydantic import ValidationError

from models.post import PostResponse
from models.user import Geo, UserResponse
from validation.validators import validate_data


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


def test_accept_coordinates_as_strings(valid_data: dict[str, Any]):
    users_raw = [valid_data]
    validation_result = validate_data(users_raw=users_raw)

    assert validation_result[0].address.geo.lat == -37.3159
    assert validation_result[0].address.geo.lng == 81.1496
    assert isinstance(validation_result[0].address.geo.lat, float)
    assert isinstance(validation_result[0].address.geo.lng, float)


def test_reject_user_id_as_string(valid_user_data: dict[str, Any]):
    valid_user_data["id"] = "1"
    users_raw = [valid_user_data]

    with pytest.raises(ValidationError) as exc_info:
        validate_data(users_raw=users_raw)

    errors = exc_info.value.errors()

    assert errors[0]["loc"] == (0, "id")


def test_validate_users_data(valid_user_data: dict[str, Any]):  # test integracyjny
    users_raw = [valid_user_data]

    result = validate_data(raw_data=users_raw, data_model=UserResponse)

    assert len(result) == 1
    assert isinstance(result[0], UserResponse)
    assert result[0].id == 1


def test_validate_incomplete_users_data(valid_user_data: dict[str, Any]):
    del valid_user_data["address"]
    users_raw = [valid_user_data]

    with pytest.raises(ValidationError) as exc_info:
        validate_data(users_raw)

    errors = exc_info.value.errors()

    assert errors[0]["loc"] == (0, "address")


def test_validate_posts_data(valid_post_data: dict[str, Any]) -> None:
    posts_raw = [valid_post_data]
    validation_result = validate_data(raw_data=posts_raw, data_model=PostResponse)

    assert len(validation_result) == 1
    assert isinstance(validation_result[0], PostResponse)
    assert validation_result[0].id == 1


def test_reject_post_user_id_as_string(valid_post_data: dict[str, Any]):
    valid_post_data["userId"] = "1"
    posts_raw = [valid_post_data]

    with pytest.raises(ValidationError) as exc_info:
        validate_data(posts_raw)

    errors = exc_info.value.errors()

    assert errors[0]["loc"] == (0, "userId")
    assert errors[0]["type"] == "int_type"


def test_reject_post_id_as_string(valid_post_data: dict[str, Any]):
    valid_post_data["id"] = "1"
    posts_raw = [valid_post_data]

    with pytest.raises(ValidationError) as exc_info:
        validate_data(posts_raw)

    errors = exc_info.value.errors()

    assert errors[0]["loc"] == (0, "id")
    assert errors[0]["type"] == "int_type"


def test_validate_data(valid_post_data, invalid_post_data):
    raw_data = [valid_post_data, invalid_post_data]

    valid_data, invalid_data = validate_data(raw_data=raw_data, data_model=PostResponse)

    assert isinstance(valid_data, list)
    assert isinstance(invalid_data, list)
    assert len(valid_data) > 0
    assert len(invalid_data) == 1

    errors = invalid_data[0]["errors"]
    assert len(errors) == 2

    assert {(error["loc"], error["type"]) for error in errors} == {
        (("title",), "string_type"),
        (("body",), "string_type"),
    }
