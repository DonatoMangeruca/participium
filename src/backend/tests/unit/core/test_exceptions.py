import pytest

from participium.core.exceptions import (
    DomainError,
    ValidationError,
    AuthenticationError,
    AuthorizationError,
    NotFoundError,
)

@pytest.mark.unit
def test_domain_error_default_status_code():
    err = DomainError("generic error")

    assert str(err) == "generic error"
    assert err.status_code == 400

@pytest.mark.unit
def test_domain_error_custom_status_code():
    err = DomainError("custom error", status_code=418)

    assert str(err) == "custom error"
    assert err.status_code == 418

@pytest.mark.unit
@pytest.mark.parametrize(
    "exception_class, expected_status",
    [
        (ValidationError, 400),
        (AuthenticationError, 401),
        (AuthorizationError, 403),
        (NotFoundError, 404),
    ],
)
def test_specific_domain_errors_have_expected_status_code(
    exception_class, expected_status
):
    err = exception_class("error message")

    assert str(err) == "error message"
    assert err.status_code == expected_status