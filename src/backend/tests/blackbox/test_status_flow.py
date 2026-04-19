from __future__ import annotations
import pytest

from participium.core.exceptions import ValidationError
from participium.core.status_flow import ensure_transition_allowed
from participium.models.enums import ReportStatus 


@pytest.mark.parametrize(
    "current_status, next_status",
    [
        (ReportStatus.PENDING_APPROVAL, ReportStatus.ASSIGNED),
        (ReportStatus.ASSIGNED,         ReportStatus.IN_PROGRESS),
        (ReportStatus.IN_PROGRESS,      ReportStatus.SUSPENDED),
        (ReportStatus.SUSPENDED,        ReportStatus.RESOLVED),
        (ReportStatus.REJECTED,         ReportStatus.REJECTED),
        (ReportStatus.RESOLVED,         ReportStatus.RESOLVED),
    ]
)
def test_allowed_transitions(self, current_status: ReportStatus, next_status: ReportStatus):
    result = ensure_transition_allowed(current_status, next_status)
    assert result is True

@pytest.mark.parametrize(
    "current_status, next_status",
    [
        (ReportStatus.PENDING_APPROVAL, ReportStatus.RESOLVED),
        (ReportStatus.ASSIGNED,         ReportStatus.REJECTED),
        (ReportStatus.IN_PROGRESS,      ReportStatus.PENDING_APPROVAL),
        (ReportStatus.REJECTED,         ReportStatus.ASSIGNED),
        (ReportStatus.RESOLVED,         ReportStatus.IN_PROGRESS),
    ]
)
def test_forbidden_transitions(self, current_status: ReportStatus, next_status: ReportStatus):
    with pytest.raises(ValidationError):
        ensure_transition_allowed(current_status, next_status)

def test_invalid_type_transition(self):
    with pytest.raises((ValidationError, ValueError, AttributeError)):
        ensure_transition_allowed(ReportStatus.PENDING_APPROVAL, "Invalid Status")