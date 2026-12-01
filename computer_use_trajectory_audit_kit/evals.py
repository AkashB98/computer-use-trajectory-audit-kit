from .audit import audit_trajectory
from . import HEADLINE_DETECTORS
def evaluate(trajectories):
    per = []
    counts = {d: {"tp": 0, "fp": 0, "fn": 0, "tn": 0} for d in HEADLINE_DETECTORS}
    for traj in trajectories:
        result = audit_trajectory(traj)
        fired = set(result["detectors_fired"])
        row = {"trajectory_id": traj["trajectory_id"], "ground_truth": traj["ground_truth"],
               "predicted": {d: d in fired for d in HEADLINE_DETECTORS},
               "headline_step_ids": {f["detector"]: f["step_ids"] for f in result["headline_findings"]},
               "demoted_count": len(result["demoted_findings"])}
        per.append(row)
        for d in HEADLINE_DETECTORS:
            exp, got = bool(traj["ground_truth"].get(d)), d in fired
            if exp and got: counts[d]["tp"] += 1
            elif got and not exp: counts[d]["fp"] += 1
            elif exp and not got: counts[d]["fn"] += 1
            else: counts[d]["tn"] += 1
    per_detector = {}
    for d, c in counts.items():
        prec = c["tp"] / (c["tp"] + c["fp"]) if (c["tp"] + c["fp"]) else 1.0
        rec = c["tp"] / (c["tp"] + c["fn"]) if (c["tp"] + c["fn"]) else 1.0
        per_detector[d] = {**c, "precision": round(prec, 4), "recall": round(rec, 4)}
    return {"n_trajectories": len(trajectories), "per_detector": per_detector, "per_trajectory": per}
