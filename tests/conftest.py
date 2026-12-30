import pytest
from sqlalchemy import create_engine, make_url
from sqlalchemy.orm import Session

from rentease.core.config import get_settings
from rentease.db.base import Base
from rentease.db.session import get_db
from rentease.main import app

url = make_url(get_settings().database_url).set(database="rentease_test")
test_engine = create_engine(url)


def get_test_db():
    with Session(test_engine) as db:
        yield db


@pytest.fixture(autouse=True)
def test_database():
    Base.metadata.create_all(test_engine)
    app.dependency_overrides[get_db] = get_test_db
    yield
    app.dependency_overrides.clear()
    Base.metadata.drop_all(test_engine)
    
    
    