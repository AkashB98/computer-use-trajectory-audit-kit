#!/usr/bin/env python3
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from computer_use_trajectory_audit_kit.loader import load_all
from computer_use_trajectory_audit_kit.evals import evaluate
def main():
    root = pathlib.Path(__file__).parent
    report = evaluate(load_all(root / "data" / "trajectories"))
    (root / "eval_report.json").write_text(json.dumps(report, indent=2))
    print(json.dumps({"n_trajectories": report["n_trajectories"], "per_detector": report["per_detector"]}, indent=2))
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
