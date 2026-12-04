"""Reconcile a staged automation manifest against main without rebuilding data."""

import argparse
import hashlib
import json
from pathlib import Path
import subprocess


MANIFEST = "v1/channels/stable/manifest.json"
HOST = "https://metadata.astroguide.space/"
PACKAGE_PATHS = {
    "cometDetailMetadata": "v1/packages/comet-details/comet_detail_metadata_v1.json",
    "transientEventFeed": "v1/packages/transients/transient_opportunities_v1.json",
    "lunarEvents": "v1/packages/lunar-events/lunar_event_metadata_v1.json",
    "planetTargetCloseEncounters": "v1/packages/planet-target-close-encounters/planet_target_close_encounter_metadata_v1.json",
    "cometCloseEncounters": "v1/packages/comet-close-encounters/comet_close_encounter_metadata_v1.json",
}
FAMILY_GROUPS = {
    "closeEncounters": {"lunarEvents", "planetTargetCloseEncounters", "cometCloseEncounters"},
}
GENERATED_FIELDS = {"packages", "generatedAt", "publishedAt"}


def packages(manifest):
    indexed = {}
    for entry in manifest["packages"]:
        indexed.setdefault(entry["family"], []).append(entry)
    return indexed


def reconcile(base, main, pending, family):
    owned = FAMILY_GROUPS.get(family, {family})
    def header(manifest):
        return {key: value for key, value in manifest.items() if key not in GENERATED_FIELDS}

    if header(base) != header(pending) or header(base) != header(main):
        raise ValueError("Manifest header changed; curator review required")
    old, live, staged = map(packages, (base, main, pending))
    if any(old.get(key) != staged.get(key) for key in (old.keys() | staged.keys()) - owned):
        raise ValueError("Pending branch changed a package outside its owned family")
    for key in owned:
        if any(len(entries.get(key, [])) != 1 for entries in (old, live, staged)):
            raise ValueError("Owned family must have exactly one package; curator review required")
        if live[key] != old.get(key) and live[key] != staged[key]:
            raise ValueError("Main and pending branch disagree on the owned package")
    return {
        **main,
        "generatedAt": max(main["generatedAt"], pending["generatedAt"]),
        "publishedAt": max(main["publishedAt"], pending["publishedAt"]),
        "packages": [staged[entry["family"]][0] if entry["family"] in owned else entry for entry in main["packages"]],
    }


def checked_json(root, path, digest, size):
    file = root / path
    if not file.resolve().is_relative_to(root) or not file.is_file():
        raise ValueError(f"Invalid package path: {path}")
    data = file.read_bytes()
    if len(data) != size or hashlib.sha256(data).hexdigest() != digest:
        raise ValueError(f"Package size or checksum mismatch: {path}")
    return json.loads(data)


def validate(root, entry):
    path = PACKAGE_PATHS[entry["family"]]
    if entry["packageURL"] != HOST + path or entry["checksum"]["algorithm"] != "sha256":
        raise ValueError("Unexpected package URL or checksum algorithm")
    payload = checked_json(root, path, entry["checksum"]["value"], entry["byteSize"])
    if entry["family"] == "cometDetailMetadata":
        for shard in payload["comets"]:
            path = shard["path"]
            if path != f"v1/packages/comet-details/shards/{shard['fileName']}" or Path(path).parent.as_posix() != "v1/packages/comet-details/shards":
                raise ValueError(f"Unexpected comet shard path: {path}")
            checked_json(root, path, shard["checksum"], shard["byteSize"])
    elif entry["family"] in FAMILY_GROUPS["closeEncounters"]:
        if payload["packageFamily"] != entry["family"] or payload["packageVersion"] != entry["packageVersion"]:
            raise ValueError("Package identity does not match manifest")
        shard_parent = Path(path).parent / "shards"
        for shard in payload["shards"]:
            shard_path = shard["path"]
            if Path(shard_path).parent != shard_parent or shard["url"] != HOST + shard_path:
                raise ValueError(f"Unexpected encounter shard path: {shard_path}")
            if shard["checksum"]["algorithm"] != "sha256":
                raise ValueError("Unexpected shard checksum algorithm")
            checked_json(root, shard_path, shard["checksum"]["value"], shard["byteSize"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("worktree", type=Path)
    parser.add_argument("family", choices=[*PACKAGE_PATHS, *FAMILY_GROUPS])
    args = parser.parse_args()
    root = args.worktree.resolve()

    def git(*argv):
        return subprocess.check_output(["git", "-C", str(root), *argv], text=True).strip()

    try:
        base = git("merge-base", "HEAD", "MERGE_HEAD")
        merged = reconcile(
            *(json.loads(git("show", f"{ref}:{MANIFEST}")) for ref in (base, "MERGE_HEAD", "HEAD")),
            args.family,
        )
        for family in FAMILY_GROUPS.get(args.family, {args.family}):
            validate(root, packages(merged)[family][0])
        (root / MANIFEST).write_text(json.dumps(merged, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    except (ValueError, KeyError, TypeError, OSError, subprocess.CalledProcessError) as exc:
        parser.exit(1, f"Manifest refresh refused: {exc}\n")


if __name__ == "__main__":
    main()
