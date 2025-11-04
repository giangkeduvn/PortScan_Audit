from src.portscan_audit.core import normalize_record, compute_checksum

def test_normalize_record_strips_none() -> None:
    out = normalize_record({" Key ": "val", "empty": None})
    assert out["key"] == "val"
    assert "empty" not in out

def test_checksum_deterministic() -> None:
    assert compute_checksum(["a", "bb"]) == compute_checksum(["a", "bb"])
