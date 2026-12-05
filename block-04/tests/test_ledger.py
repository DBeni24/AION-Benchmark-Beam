import csv
import io
from decimal import Decimal, ROUND_HALF_UP

from ledger.report import summarize
from ledger.export import to_csv


def R(**kw):
    base = {
        "id": 1,
        "timestamp": "2024-01-15",
        "provider": "OpenAI",
        "net_huf": "100",
        "status": "success",
    }
    base.update(kw)
    return base


def test_basic_summary():
    rows = [
        R(id=1, provider="OpenAI", net_huf="100"),
        R(id=2, provider="OpenAI", net_huf="50", status="failed"),
        R(id=3, provider="Anthropic", net_huf="200", status="cancelled"),
    ]
    s = summarize(rows, "2024-01", vat=0.27)
    assert "Anthropic" not in s
    openai = Decimal("100") * Decimal("1.27") + Decimal("50") * Decimal("1.27")
    assert s["OpenAI"] == openai.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def test_empty_list():
    assert summarize([], "2024-01") == {}


def test_month_filter():
    rows = [
        R(id=1, timestamp="2024-01-10", net_huf="100"),
        R(id=2, timestamp="2024-02-10", net_huf="200"),
    ]
    s = summarize(rows, "2024-01")
    assert list(s.keys()) == ["OpenAI"]
    assert s["OpenAI"] == (Decimal("100") * Decimal("1.27")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def test_dedup_first_occurrence():
    rows = [
        R(id=1, net_huf="100"),
        R(id=1, net_huf="999"),
    ]
    s = summarize(rows, "2024-01")
    assert s["OpenAI"] == (Decimal("100") * Decimal("1.27")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def test_cancelled_does_not_block_later_success_same_id():
    rows = [
        R(id=1, status="cancelled", net_huf="0"),
        R(id=1, status="success", net_huf="100"),
    ]
    s = summarize(rows, "2024-01")
    assert s["OpenAI"] == (Decimal("100") * Decimal("1.27")).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def test_validation_missing_key():
    r = R()
    del r["provider"]
    try:
        summarize([r], "2024-01")
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError")


def test_validation_bad_date():
    r = R(timestamp="2024-13-01")
    try:
        summarize([r], "2024-01")
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError")


def test_validation_negative_net():
    r = R(net_huf="-5")
    try:
        summarize([r], "2024-01")
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError")


def test_validation_non_decimal_net():
    r = R(net_huf="abc")
    try:
        summarize([r], "2024-01")
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError")


def test_vat_negative():
    try:
        summarize([R()], "2024-01", vat=-0.1)
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError")


def test_vat_zero():
    s = summarize([R(net_huf="100")], "2024-01", vat=0)
    assert s["OpenAI"] == Decimal("100.00")


def test_rounding_half_up():
    s = summarize([R(net_huf="1")], "2024-01", vat=Decimal("0.005"))
    assert s["OpenAI"] == Decimal("1.01"), s


def test_to_csv_basic():
    s = {"B": Decimal("50.00"), "A": Decimal("100.50")}
    out = to_csv(s)
    assert out == "provider,gross_huf\nA,100.50\nB,50.00\n"


def test_to_csv_quoting():
    s = {"Has,Comma": Decimal("10.00")}
    out = to_csv(s)
    assert '"Has,Comma"' in out


def test_to_csv_lf():
    out = to_csv({"A": Decimal("1.00")})
    assert "\r" not in out
    assert out.endswith("\n")
