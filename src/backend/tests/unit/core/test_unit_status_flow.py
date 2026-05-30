"""Unit tests for the status_flow module.
Tests cover all valid transitions, invalid transitions, self-transitions, and error cases.
"""

import pytest

from participium.core.exceptions import ValidationError
from participium.core.status_flow import ensure_transition_allowed
from participium.models.enums import ReportStatus

@pytest.mark.unit
class TestStatusFlow:
    @pytest.mark.parametrize(
        "current,next_status",
        [
            (ReportStatus.PENDING_APPROVAL, ReportStatus.ASSIGNED),
            (ReportStatus.PENDING_APPROVAL, ReportStatus.REJECTED),
            (ReportStatus.ASSIGNED, ReportStatus.IN_PROGRESS),
            (ReportStatus.ASSIGNED, ReportStatus.SUSPENDED),
            (ReportStatus.ASSIGNED, ReportStatus.RESOLVED),
            (ReportStatus.IN_PROGRESS, ReportStatus.SUSPENDED),
            (ReportStatus.IN_PROGRESS, ReportStatus.RESOLVED),
            (ReportStatus.SUSPENDED, ReportStatus.IN_PROGRESS),
            (ReportStatus.SUSPENDED, ReportStatus.RESOLVED),
        ],
    )
    def test_valid_transitions(self, current, next_status):
        result = ensure_transition_allowed(current, next_status)
        assert result is True

    @pytest.mark.parametrize(
        "current,next_status",
        [
            (ReportStatus.PENDING_APPROVAL, ReportStatus.IN_PROGRESS),
            (ReportStatus.PENDING_APPROVAL, ReportStatus.SUSPENDED),
            (ReportStatus.PENDING_APPROVAL, ReportStatus.RESOLVED),
            (ReportStatus.ASSIGNED, ReportStatus.PENDING_APPROVAL),
            (ReportStatus.ASSIGNED, ReportStatus.REJECTED),
            (ReportStatus.IN_PROGRESS, ReportStatus.PENDING_APPROVAL),
            (ReportStatus.IN_PROGRESS, ReportStatus.ASSIGNED),
            (ReportStatus.IN_PROGRESS, ReportStatus.REJECTED),
            (ReportStatus.SUSPENDED, ReportStatus.PENDING_APPROVAL),
            (ReportStatus.SUSPENDED, ReportStatus.ASSIGNED),
            (ReportStatus.SUSPENDED, ReportStatus.REJECTED),
            (ReportStatus.REJECTED, ReportStatus.PENDING_APPROVAL),
            (ReportStatus.REJECTED, ReportStatus.ASSIGNED),
            (ReportStatus.REJECTED, ReportStatus.IN_PROGRESS),
            (ReportStatus.REJECTED, ReportStatus.SUSPENDED),
            (ReportStatus.REJECTED, ReportStatus.RESOLVED),
            (ReportStatus.RESOLVED, ReportStatus.PENDING_APPROVAL),
            (ReportStatus.RESOLVED, ReportStatus.ASSIGNED),
            (ReportStatus.RESOLVED, ReportStatus.IN_PROGRESS),
            (ReportStatus.RESOLVED, ReportStatus.SUSPENDED),
            (ReportStatus.RESOLVED, ReportStatus.REJECTED),
        ],
    )
    def test_invalid_transitions(self, current, next_status):
        with pytest.raises(ValidationError):
            ensure_transition_allowed(current, next_status)

    @pytest.mark.parametrize(
        "status",
        [
            ReportStatus.PENDING_APPROVAL,
            ReportStatus.ASSIGNED,
            ReportStatus.IN_PROGRESS,
            ReportStatus.SUSPENDED,
            ReportStatus.REJECTED,
            ReportStatus.RESOLVED,
        ],
    )
    def test_self_transitions(self, status):
        result = ensure_transition_allowed(status, status)
        assert result is True
