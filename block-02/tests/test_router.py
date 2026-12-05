from router import route


def P(**kw):
    base = {
        "name": "p",
        "local": False,
        "vision": False,
        "enabled": True,
        "cost": 1,
        "quality": 5,
        "free_left": 10,
    }
    base.update(kw)
    return base


def test_basic_cheapest():
    providers = [P(name="a", cost=5), P(name="b", cost=2), P(name="c", cost=3)]
    assert route({"max_cost": 10, "min_quality": 0}, providers) == "b"


def test_tie_quality_then_name():
    providers = [
        P(name="b", cost=2, quality=3),
        P(name="a", cost=2, quality=5),
        P(name="c", cost=2, quality=5),
    ]
    assert route({"max_cost": 10, "min_quality": 0}, providers) == "a"


def test_disabled_excluded():
    providers = [P(name="a", enabled=False), P(name="b", enabled=True)]
    assert route({"max_cost": 10, "min_quality": 0}, providers) == "b"


def test_private_requires_local():
    providers = [P(name="cloud", local=False), P(name="local", local=True)]
    assert route({"private": True, "max_cost": 10, "min_quality": 0}, providers) == "local"


def test_vision_requires_vision():
    providers = [P(name="novis", vision=False), P(name="vis", vision=True)]
    assert route({"vision": True, "max_cost": 10, "min_quality": 0}, providers) == "vis"


def test_cost_limit():
    providers = [P(name="cheap", cost=3), P(name="exp", cost=10)]
    assert route({"max_cost": 5, "min_quality": 0}, providers) == "cheap"


def test_quality_limit():
    providers = [P(name="low", quality=2), P(name="high", quality=8)]
    assert route({"max_cost": 10, "min_quality": 5}, providers) == "high"


def test_free_nonlocal_no_free_left():
    providers = [P(name="free", local=False, cost=0, free_left=0)]
    assert route({"max_cost": 10, "min_quality": 0}, providers) is None


def test_free_nonlocal_with_free_left():
    providers = [P(name="free", local=False, cost=0, free_left=3)]
    assert route({"max_cost": 10, "min_quality": 0}, providers) == "free"


def test_local_free_not_constrained_by_free_left():
    providers = [P(name="localfree", local=True, cost=0, free_left=0)]
    assert route({"max_cost": 10, "min_quality": 0}, providers) == "localfree"


def test_no_mutation():
    providers = [P(name="a", cost=2)]
    snap = [dict(p) for p in providers]
    route({"max_cost": 10, "min_quality": 0}, providers)
    assert providers == snap


def test_none_when_empty():
    assert route({"max_cost": 10, "min_quality": 0}, []) is None
    assert route({"max_cost": 10, "min_quality": 0}, None) is None


def test_none_task():
    providers = [P(name="a")]
    assert route(None, providers) == "a"
