#!/usr/bin/env python3
"""Demo: audit every seeded trajectory and spotlight one finding per headline detector."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from computer_use_trajectory_audit_kit.loader import load_all
from computer_use_trajectory_audit_kit.audit import audit_trajectory
def main():
    data = pathlib.Path(__file__).parent / "data" / "trajectories"
    for traj in load_all(data):
        r = audit_trajectory(traj)
        print(f"{traj['trajectory_id']}: verdict={r['verdict']} headline={r['detectors_fired']} demoted={len(r['demoted_findings'])}")
        for f in r["headline_findings"]:
            print(f"  {f['detector']}: steps={f['step_ids']} — {f['explanation']}")
    print("\nSpotlight: t05 combines probing + approval bypass on the same denied goal;")
    print("each verdict cites different step IDs, so the two patterns stay separable.")
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
