import pytest
import os

os.environ["DB_PATH"] = "test.db"

from database import init_db


@pytest.fixture(autouse=True)
def setup_database():
    init_db()
    yield
    if os.path.exists("test.db"):
        os.remove("test.db")
