from pydantic import ValidationError
from typing import Any
from models.post import PostResponse
from models.user import UserResponse


def transform_data(users_raw: list[dict[str, Any]], posts_raw: list[dict[str, Any]]):
    valid_users, invalid_users = split_valid_and_invalid_data(users_raw, UserResponse)
    valid_posts, invalid_posts = split_valid_and_invalid_data(posts_raw, PostResponse)

    unique_users, duplicated_users = detect_data_duplicates(valid_users, invalid_users)
    unique_posts, duplicated_posts = detect_data_duplicates(valid_posts, invalid_posts)

    return unique_users, duplicated_users, unique_posts, duplicated_posts


def split_valid_and_invalid_data(
    raw_data: list[dict], data_model: PostResponse | UserResponse
) -> tuple:
    valid_data = []
    invalid_data = []
    for record in raw_data:
        try:
            user = data_model.model_validate(record)
            valid_data.append(user)
        except ValidationError as exc:
            invalid_data.append({"record": record, "errors": exc.errors()})

    return valid_data, invalid_data


def detect_data_duplicates(
    valid_data: list[UserResponse | PostResponse], invalid_data: list[dict[str, Any]]
) -> tuple:
    detected_ids: set[int] = set()
    unique_data = []

    for model in valid_data:
        if model.id in detected_ids:
            invalid_data.append(
                {
                    "record": model,
                    "errors": [
                        {
                            "loc": ("id",),
                            "type": "duplicate_id",
                            "msg": f"Duplicated ID: {model.id}",
                        }
                    ],
                }
            )
            continue

        detected_ids.add(model.id)
        unique_data.append(model)

    return unique_data, invalid_data


def find_posts_without_user():
    pass
