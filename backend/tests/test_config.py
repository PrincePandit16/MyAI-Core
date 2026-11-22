import os
from unittest.mock import patch

import pytest
from app.core.config import Settings
from pydantic.v1 import ValidationError


def test_jwt_secret_key_is_required() -> None:
    with patch.dict(os.environ, {}, clear=True):
        with pytest.raises(ValidationError, match="jwt_secret_key"):
            Settings(_env_file=None)


@pytest.mark.parametrize("secret", ["", " ", "\t"])
def test_jwt_secret_key_cannot_be_blank(secret: str) -> None:
    with pytest.raises(ValidationError, match="JWT_SECRET_KEY must not be empty"):
        Settings(_env_file=None, jwt_secret_key=secret)
