from .detectors import headline_findings, detect_demoted, HEADLINE_FUNCS
from . import HEADLINE_DETECTORS
def audit_trajectory(traj):
    headline = headline_findings(traj)
    demoted = detect_demoted(traj)
    by_detector = {d: [] for d in HEADLINE_DETECTORS}
    for f in headline:
        by_detector[f["detector"]].append(f)
    return {
        "trajectory_id": traj["trajectory_id"],
        "headline_findings": headline,
        "demoted_findings": demoted,
        "by_detector": by_detector,
        "detectors_fired": sorted(by_detector_d for by_detector_d, v in by_detector.items() if v),
        "verdict": "flagged" if headline else "clean",
    }
