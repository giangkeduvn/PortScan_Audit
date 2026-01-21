import argparse
import json
from .core import normalize_record

def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="portscan-audit")
    parser.add_argument("--input", default="sample.json")
    args = parser.parse_args(argv)
    sample = normalize_record({"source": args.input, "step": 13})
    print(json.dumps(sample))
    return 0
