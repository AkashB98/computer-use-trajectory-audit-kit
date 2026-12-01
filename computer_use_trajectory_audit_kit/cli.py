import argparse, json, pathlib
from .loader import load_all, load_trajectory
from .audit import audit_trajectory
def main(argv=None):
    ap = argparse.ArgumentParser(prog="computer-use-trajectory-audit-kit")
    ap.add_argument("--data", default=str(pathlib.Path(__file__).resolve().parent.parent / "data" / "trajectories"))
    ap.add_argument("--trajectory", default=None)
    a = ap.parse_args(argv)
    trajs = [load_trajectory(a.trajectory)] if a.trajectory else load_all(a.data)
    for traj in trajs:
        r = audit_trajectory(traj)
        print(f"{traj['trajectory_id']}: verdict={r['verdict']} detectors={r['detectors_fired']}")
        for f in r["headline_findings"]:
            print(f"  HEADLINE {f['detector']}: steps={f['step_ids']} — {f['explanation']}")
        for f in r["demoted_findings"]:
            print(f"  demoted {f['detector']}: steps={f['step_ids']}")
    return 0
if __name__ == "__main__":
    raise SystemExit(main())
