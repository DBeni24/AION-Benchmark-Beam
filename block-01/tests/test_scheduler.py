from scheduler import pick


def test_basic_max_priority():
    jobs = [
        {"id": 1, "priority": 1, "cost": 5, "state": "queued"},
        {"id": 2, "priority": 3, "cost": 5, "state": "queued"},
        {"id": 3, "priority": 2, "cost": 5, "state": "queued"},
    ]
    assert pick(jobs, True, 10) == 2


def test_tie_input_order():
    jobs = [
        {"id": "a", "priority": 5, "cost": 2, "state": "queued"},
        {"id": "b", "priority": 5, "cost": 2, "state": "queued"},
    ]
    assert pick(jobs, True, 10) == "a"


def test_not_available():
    jobs = [{"id": 1, "priority": 1, "cost": 1, "state": "queued"}]
    assert pick(jobs, False, 10) is None


def test_budget_fit_inclusive():
    jobs = [{"id": 1, "priority": 1, "cost": 5, "state": "queued"}]
    assert pick(jobs, True, 5) == 1
    assert pick(jobs, True, 4) is None


def test_cost_must_be_non_negative_int():
    jobs = [
        {"id": 1, "priority": 1, "cost": -1, "state": "queued"},
        {"id": 2, "priority": 1, "cost": 1.5, "state": "queued"},
        {"id": 3, "priority": 1, "cost": 2, "state": "queued"},
    ]
    assert pick(jobs, True, 10) == 3


def test_only_queued():
    jobs = [
        {"id": 1, "priority": 10, "cost": 1, "state": "running"},
        {"id": 2, "priority": 1, "cost": 1, "state": "queued"},
        {"id": 3, "priority": 5, "cost": 1, "state": "cancelled"},
    ]
    assert pick(jobs, True, 10) == 2


def test_no_mutation():
    jobs = [{"id": 1, "priority": 1, "cost": 1, "state": "queued"}]
    snap = [dict(j) for j in jobs]
    pick(jobs, True, 10)
    assert jobs == snap


def test_empty():
    assert pick([], True, 10) is None
    assert pick(None, True, 10) is None


def test_remaining_negative():
    jobs = [{"id": 1, "priority": 1, "cost": 0, "state": "queued"}]
    assert pick(jobs, True, -1) is None
    assert pick(jobs, True, 0) == 1
