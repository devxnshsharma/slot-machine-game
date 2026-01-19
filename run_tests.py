"""Entry point for running tests."""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from tests.test_game import run_tests

if __name__ == "__main__":
    sys.exit(run_tests(verbosity=2))
