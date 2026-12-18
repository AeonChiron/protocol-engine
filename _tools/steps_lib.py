"""Shared loader for steps.json. Standard library only."""
import json
import sys
from pathlib import Path


def load(record):
    p = Path(record)
    if p.is_dir():
        p = p / "steps.json"
    if not p.exists():
        root = Path(__file__).resolve().parent.parent
        p = root / record / "steps.json"
    with open(p, encoding="utf-8") as f:
        return p, json.load(f)
