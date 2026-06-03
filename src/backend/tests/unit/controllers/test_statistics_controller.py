import pytest
from unittest.mock import Mock

from participium.controllers.statistics_controller import StatisticsController


GRANULARITY = "week"


@pytest.fixture
def statistics_service():
    return Mock()


@pytest.fixture
def controller(statistics_service):
    return StatisticsController(statistics_service)

@pytest.mark.unit
def test_init_sets_statistics_service(statistics_service):
    controller = StatisticsController(statistics_service)

    assert controller.statistics_service == statistics_service

@pytest.mark.unit
def test_public_statistics_delegates_to_statistics_service(controller, statistics_service):
    statistics = {
        "reports_by_category": {"Roads": 2},
        "trends": {"2026-W20": 2},
        "total_reports": 2,
    }
    statistics_service.public_statistics.return_value = statistics

    result = controller.public_statistics(GRANULARITY)

    statistics_service.public_statistics.assert_called_once_with(GRANULARITY)
    assert result == statistics
