import uuid
from typing import Any

from django.core.validators import RegexValidator
from django.db import models


class UUIDPrimaryKeyField(models.UUIDField):
    """
    A UUID field that automatically sets itself as the primary key.

    This field automatically configures itself as:
    - primary_key=True
    - unique=True
    - editable=False

    A UUID4 value is generated when the instance is created (``default``), so
    the primary key is available before saving and ``bulk_create`` works.
    """

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        """
        Initialize the UUID primary key field.

        Args:
            *args: Variable length argument list passed to parent class
            **kwargs: Arbitrary keyword arguments passed to parent class
        """
        kwargs["primary_key"] = True
        kwargs["unique"] = True
        kwargs["editable"] = False
        kwargs.setdefault("default", uuid.uuid4)
        super().__init__(*args, **kwargs)


class CharFieldDigitsOnly(models.CharField):
    """
    A CharField that only accepts digits and whitespace characters.

    This field validates that the input contains only digits (0-9) and
    whitespace characters. It's useful for fields like phone numbers,
    postal codes, or other numeric identifiers that may contain spaces.
    """

    default_validators = [
        RegexValidator(
            r"^([\s\d]+)$", "Only digits and whitespace characters are allowed."
        )
    ]
