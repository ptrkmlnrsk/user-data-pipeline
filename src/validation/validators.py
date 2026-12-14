from pydantic import ValidationError

from models.post import PostResponse
from models.user import UserResponse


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
