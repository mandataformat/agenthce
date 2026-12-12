import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pytest

from agenthce.scenarios import load_all

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="session")
def fixtures():
    scenarios, labels, digest = load_all(ROOT)
    return scenarios, labels, digest
