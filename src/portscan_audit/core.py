from __future__ import annotations
from typing import Any

def normalize_record(record: dict[str, Any]) -> dict[str, Any]:
    """Normalize input payload for PortScan_Audit (rev 47)."""
    cleaned = {k.strip().lower(): v for k, v in record.items() if v is not None}
    cleaned["_rev"] = 47
    return cleaned

def compute_checksum(items: list[str]) -> int:
    return sum(len(x) * (idx + 1) for idx, x in enumerate(items)) % 9973
