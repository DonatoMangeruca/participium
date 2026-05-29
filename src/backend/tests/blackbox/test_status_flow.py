from __future__ import annotations
import pytest

from participium.core.exceptions import ValidationError
from participium.core.status_flow import ensure_transition_allowed
from participium.models.enums import ReportStatus 

@pytest.fixture
def valid_status_combinations():
    return (
        (ReportStatus.PENDING_APPROVAL, (ReportStatus.PENDING_APPROVAL, ReportStatus.ASSIGNED, ReportStatus.REJECTED)),
        (ReportStatus.ASSIGNED, (ReportStatus.ASSIGNED, ReportStatus.IN_PROGRESS, ReportStatus.SUSPENDED, ReportStatus.RESOLVED)),
        (ReportStatus.IN_PROGRESS, (ReportStatus.IN_PROGRESS, ReportStatus.SUSPENDED, ReportStatus.RESOLVED)),
        (ReportStatus.SUSPENDED, (ReportStatus.SUSPENDED, ReportStatus.IN_PROGRESS, ReportStatus.RESOLVED)),
        (ReportStatus.REJECTED, (ReportStatus.REJECTED,)),
        (ReportStatus.RESOLVED, (ReportStatus.RESOLVED,))
    )

@pytest.fixture
def invalid_status_combinations(valid_status_combinations):
    combinations = []
    for status, valid_statuses in valid_status_combinations:
        combinations.append(
            (status, tuple([s for s in ReportStatus if s not in valid_statuses]))
        )
    return tuple(combinations)

def test_allowed_transitions(valid_status_combinations):
    for prev_status, valid_statuses in valid_status_combinations:
        for status in valid_statuses:
            result = ensure_transition_allowed(prev_status, status)
            assert result == True

def test_forbidden_transitions(invalid_status_combinations):
    for prev_status, invalid_statuses in invalid_status_combinations:
        for status in invalid_statuses:
            with pytest.raises(ValidationError):
                ensure_transition_allowed(prev_status, status)

def test_invalid_type_transition():
    with pytest.raises(AttributeError):
        ensure_transition_allowed(ReportStatus.PENDING_APPROVAL, "Invalid Status")

@pytest.mark.parametrize(
    "current_status, next_status",
    [
        (None, ReportStatus.ASSIGNED),   
        (ReportStatus.ASSIGNED, None),   
        (None, None),                    
    ],
)
def test_null_transitions(current_status, next_status):
    if current_status is None and next_status is None:
        assert ensure_transition_allowed(current_status, next_status) is True
    else:
        with pytest.raises(AttributeError):
            ensure_transition_allowed(current_status, next_status)