# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""Make the repo root importable when running pytest from tests/."""

import sys
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))
