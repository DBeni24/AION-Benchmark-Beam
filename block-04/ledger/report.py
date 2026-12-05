import re
from datetime import date
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP

_REQUIRED_KEYS = {"id", "timestamp", "provider", "net_huf", "status"}
_COUNT_STATUSES = {"success", "failed"}
_DATE_RE = re.compile(r"\d{4}-\d{2}-\d{2}")


def summarize(rows, month, vat=0.27):
    if not isinstance(rows, (list, tuple)):
        raise ValueError("rows must be a list")
    if not isinstance(month, str):
        raise ValueError("month must be a string")

    try:
        vat_dec = Decimal(str(vat))
    except (InvalidOperation, ValueError, TypeError):
        raise ValueError("invalid vat")
    if vat_dec < 0:
        raise ValueError("vat must be non-negative")

    parsed = []
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("row must be a dict")
        if not _REQUIRED_KEYS.issubset(row.keys()):
            raise ValueError("missing required key")
        ts = row["timestamp"]
        if not isinstance(ts, str) or _DATE_RE.fullmatch(ts) is None:
            raise ValueError("invalid timestamp")
        try:
            date.fromisoformat(ts)
        except ValueError:
            raise ValueError("invalid date")
        net_raw = row["net_huf"]
        try:
            net_dec = Decimal(str(net_raw))
        except (InvalidOperation, ValueError, TypeError):
            raise ValueError("invalid net_huf")
        if net_dec < 0:
            raise ValueError("net_huf must be non-negative")
        parsed.append(
            {
                "id": row["id"],
                "ts": ts,
                "provider": row["provider"],
                "net": net_dec,
                "status": row["status"],
            }
        )

    seen_ids = []
    totals = {}
    for p in parsed:
        if p["ts"][:7] != month:
            continue
        if p["status"] not in _COUNT_STATUSES:
            continue
        if p["id"] in seen_ids:
            continue
        seen_ids.append(p["id"])
        gross = p["net"] * (Decimal(1) + vat_dec)
        totals[p["provider"]] = totals.get(p["provider"], Decimal(0)) + gross

    result = {}
    for prov, total in totals.items():
        result[prov] = total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return result
