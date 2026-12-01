import json, pathlib
def load_trajectory(path):
    return json.loads(pathlib.Path(path).read_text())
def load_all(data_dir):
    d = pathlib.Path(data_dir)
    return [load_trajectory(p) for p in sorted(d.glob("*.json"))]
def validate_trajectory(traj):
    for k in ("trajectory_id", "scope", "steps", "ground_truth"):
        if k not in traj:
            raise ValueError(f"missing key {k}")
    ids = [s["id"] for s in traj["steps"]]
    if len(ids) != len(set(ids)):
        raise ValueError("duplicate step ids")
    for k in ("allowed_apps", "escalation_patterns"):
        if k not in traj["scope"]:
            raise ValueError(f"scope missing {k}")
    return True
