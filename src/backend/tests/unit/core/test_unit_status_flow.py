"""Unit tests for the status_flow module.
Tests cover all valid transitions, invalid transitions, self-transitions, and error cases.
"""

import pytest

from participium.core.exceptions import ValidationError
from participium.core.status_flow import ensure_transition_allowed
from participium.models.enums import ReportStatus


class TestEnsureTransitionAllowed:

    # ========== Valid Transitions ==========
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
        """Test all valid state transitions."""
        result = ensure_transition_allowed(current, next_status)
        assert result is True

    # ========== Invalid Transitions ==========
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
        """Test all invalid state transitions."""
        with pytest.raises(ValidationError):
            ensure_transition_allowed(current, next_status)

    # ========== Self-Transitions ==========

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
        """Test that all statuses can transition to themselves."""
        result = ensure_transition_allowed(status, status)
        assert result is True

    # ========== Error Message Validation ==========
    def test_error_message_contains_status_values(self):
        """Test that ValidationError message contains the status values."""
        with pytest.raises(ValidationError) as exc_info:
            ensure_transition_allowed(
                ReportStatus.PENDING_APPROVAL, ReportStatus.IN_PROGRESS
            )
        error_message = str(exc_info.value)
        assert "Pending Approval" in error_message
        assert "In Progress" in error_message
        assert "not allowed" in error_message

    def test_error_message_format(self):
        """Test that ValidationError message has the expected format."""
        with pytest.raises(ValidationError) as exc_info:
            ensure_transition_allowed(ReportStatus.ASSIGNED, ReportStatus.REJECTED)
        error_message = str(exc_info.value)
        assert "Transition from" in error_message
        assert "to" in error_message
        assert "is not allowed" in error_message
