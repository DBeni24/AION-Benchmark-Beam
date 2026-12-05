import csv
import io
from decimal import Decimal, ROUND_HALF_UP


def to_csv(summary):
    if not isinstance(summary, dict):
        raise ValueError("summary must be a dict")
    buf = io.StringIO()
    writer = csv.writer(buf, lineterminator="\n", quoting=csv.QUOTE_MINIMAL)
    writer.writerow(["provider", "gross_huf"])
    for provider in sorted(summary.keys()):
        value = Decimal(str(summary[provider]))
        value = value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        writer.writerow([provider, f"{value:.2f}"])
    return buf.getvalue()
