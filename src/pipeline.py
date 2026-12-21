import logging

from data_access.api_client import JSONPlaceholderClient
from loaders.load_to_db import DatabaseLoader
from models.post import PostResponse
from models.user import UserResponse
from validation.validators import split_valid_and_invalid_data

logger = logging.getLogger(__name__)


def run_pipeline():
    logger.info("Define client")
    client = JSONPlaceholderClient(base_url="https://jsonplaceholder.typicode.com/")

    logger.info("Get users data")
    users_raw = client.get_users()

    logger.info("Get posts data")
    posts_raw = client.get_posts()

    logger.info("Validate users data")
    valid_users, invalid_users = split_valid_and_invalid_data(users_raw, UserResponse)

    logger.info("Validate posts data")
    valid_posts, invalid_posts = split_valid_and_invalid_data(posts_raw, PostResponse)

    logger.info("Split valid data from invalid data")
    valid_data = (valid_users, valid_posts)
    invalid_data = (invalid_users, invalid_posts)

    logger.info("Saving raw data to database")
    DatabaseLoader.load_raw_valid_data_to_database(valid_data)
    DatabaseLoader.load_raw_invalid_data_to_database(invalid_data)
