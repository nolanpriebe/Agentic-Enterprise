"""Opt-in Codex audits of synthetic automation file snapshots."""
from pathlib import Path
import sys

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from evaluations.live_trial import main

    main()
