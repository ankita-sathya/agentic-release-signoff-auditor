import pytest
from src.main import aggregate_coverage, calculate_ddr, evaluate_open_blockers, demo

def test_aggregate_coverage():
    test_results = {'unit': 90, 'integration': 85, 'system': 95}
    assert aggregate_coverage(test_results) == 90.0

def test_calculate_ddr():
    metrics = {'defects': 10, 'lines_of_code': 1000}
    assert calculate_ddr(metrics) == pytest.approx(0.01)

def test_evaluate_open_blockers():
    blockers = [{'id': 1, 'status': 'closed'}, {'id': 2, 'status': 'open'}]
    assert evaluate_open_blockers(blockers) is True

def test_demo():
    result = demo()
    assert result['coverage'] == 90.0
    assert result['ddr'] == pytest.approx(0.01)
    assert result['open_blockers'] is True
    assert result['verdict'] == 'rejected'
