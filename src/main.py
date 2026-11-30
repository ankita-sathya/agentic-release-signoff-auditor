import json

def aggregate_coverage(test_results: dict) -> float:
    """Aggregate test coverage from test results."""
    return sum(test_results.values()) / len(test_results)

def calculate_ddr(metrics: dict) -> float:
    """Calculate DDR (Defect Density Rate) from metrics."""
    return metrics['defects'] / metrics['lines_of_code']

def evaluate_open_blockers(blockers: list) -> bool:
    """Evaluate if there are open blockers."""
    return any(blocker['status'] != 'closed' for blocker in blockers)

def demo() -> dict:
    """Run the sign-off agent on small sample data."""
    test_results = {'unit': 90, 'integration': 85, 'system': 95}
    metrics = {'defects': 10, 'lines_of_code': 1000}
    blockers = [{'id': 1, 'status': 'closed'}, {'id': 2, 'status': 'open'}]
    coverage = aggregate_coverage(test_results)
    ddr = calculate_ddr(metrics)
    open_blockers = evaluate_open_blockers(blockers)
    return {
        'coverage': coverage,
        'ddr': ddr,
        'open_blockers': open_blockers,
        'verdict': 'approved' if coverage > 90 and ddr < 0.01 and not open_blockers else 'rejected'
    }

if __name__ == "__main__":
    print(json.dumps(demo(), indent=2))
