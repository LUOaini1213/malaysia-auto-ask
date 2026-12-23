# -*- coding: utf-8 -*-
"""Rebuild the demo database (SQLite) from the brand-year anchors and the fixed split weights in malaysia_ask/db.py.

    python scripts/seed.py        # prints the path of the database it wrote
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from malaysia_ask.db import seed

print(seed())
