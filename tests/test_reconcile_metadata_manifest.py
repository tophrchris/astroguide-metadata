import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from scripts.reconcile_metadata_manifest import HOST, PACKAGE_PATHS, FAMILY_GROUPS, reconcile, validate


TNS = "transientEventFeed"
AERITH = "cometDetailMetadata"


def manifest(tns=1, aerith=1, time="2026-11-07T00:00:00Z"):
    return {
        "schemaVersion": 1,
        "channel": "stable",
        "generatedAt": time,
        "publishedAt": time,
        "packages": [
            {"family": TNS, "packageVersion": tns},
            {"family": AERITH, "packageVersion": aerith},
        ],
    }


class ReconcileManifestTests(unittest.TestCase):
    def test_encounter_group_preserves_concurrent_tns_and_equipment(self):
        base = manifest()
        for family in sorted(FAMILY_GROUPS["closeEncounters"]):
            base["packages"].append({"family": family, "packageVersion": 1})
        live = json.loads(json.dumps(base))
        pending = json.loads(json.dumps(base))
        live["packages"][0]["packageVersion"] = 2
        live["packages"].append({"family": "equipmentCatalog", "packageVersion": 4})
        for entry in pending["packages"][2:]:
            entry["packageVersion"] = 3
        merged = reconcile(base, live, pending, "closeEncounters")
        self.assertEqual(merged["packages"][0]["packageVersion"], 2)
        self.assertEqual(merged["packages"][-1]["packageVersion"], 4)
        self.assertTrue(all(entry["packageVersion"] == 3 for entry in merged["packages"][2:-1]))
        live["packages"][2]["packageVersion"] = 9
        with self.assertRaisesRegex(ValueError, "disagree"):
            reconcile(base, live, pending, "closeEncounters")

    def test_encounter_shards_are_checked(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            family = "lunarEvents"
            path = PACKAGE_PATHS[family]
            shard = Path(path).parent / "shards/month.json"
            (root / shard).parent.mkdir(parents=True)
            (root / shard).write_bytes(b"{}")
            payload = {"packageFamily": family, "packageVersion": "v1", "shards": [{
                "path": shard.as_posix(), "url": HOST + shard.as_posix(), "byteSize": 2,
                "checksum": {"algorithm": "sha256", "value": hashlib.sha256(b"{}").hexdigest()},
            }]}
            data = json.dumps(payload).encode()
            (root / path).write_bytes(data)
            entry = {"family": family, "packageVersion": "v1", "packageURL": HOST + path,
                     "byteSize": len(data), "checksum": {"algorithm": "sha256", "value": hashlib.sha256(data).hexdigest()}}
            validate(root, entry)
            (root / shard).write_bytes(b"[]")
            with self.assertRaisesRegex(ValueError, "checksum"):
                validate(root, entry)

    def test_both_merge_orders_keep_both_updates(self):
        newer = "2026-11-09T00:00:00Z"
        for live, staged, family in [
            (manifest(aerith=2, time=newer), manifest(tns=2), TNS),
            (manifest(tns=2), manifest(aerith=2, time=newer), AERITH),
        ]:
            with self.subTest(family=family):
                self.assertEqual(reconcile(manifest(), live, staged, family), manifest(2, 2, newer))

    def test_refuses_competing_changes_to_same_family(self):
        with self.assertRaisesRegex(ValueError, "disagree"):
            reconcile(manifest(), manifest(tns=2), manifest(tns=3), TNS)

    def test_refuses_staged_edits_to_unowned_family(self):
        with self.assertRaisesRegex(ValueError, "outside"):
            reconcile(manifest(), manifest(), manifest(2, 2), TNS)

    def test_preserves_main_package_variants(self):
        live = manifest()
        variants = [
            {"family": "anotherPackage", "packageURL": "north.json"},
            {"family": "anotherPackage", "packageURL": "south.json"},
        ]
        live["packages"].extend(variants)
        self.assertEqual(reconcile(manifest(), live, manifest(tns=2), TNS)["packages"][-2:], variants)

    def test_checks_staged_payload_bytes(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            path = PACKAGE_PATHS[TNS]
            file = root / path
            file.parent.mkdir(parents=True)
            data = b'{"opportunities":[]}'
            file.write_bytes(data)
            entry = {
                "family": TNS, "packageURL": HOST + path, "byteSize": len(data),
                "checksum": {"algorithm": "sha256", "value": hashlib.sha256(data).hexdigest()},
            }
            validate(root, entry)
            file.write_bytes(data.replace(b"[]", b"{}"))
            with self.assertRaisesRegex(ValueError, "checksum"):
                validate(root, entry)

    def test_checks_aerith_shards_as_well_as_index(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            path = PACKAGE_PATHS[AERITH]
            name = "COMET_10P_v1.json"
            shard = Path(path).parent / "shards" / name
            (root / shard).parent.mkdir(parents=True)
            (root / shard).write_bytes(b"{}")
            data = json.dumps({"comets": [{
                "fileName": name, "path": shard.as_posix(), "byteSize": 2,
                "checksum": hashlib.sha256(b"{}").hexdigest(),
            }]}).encode()
            (root / path).write_bytes(data)
            entry = {
                "family": AERITH, "packageURL": HOST + path, "byteSize": len(data),
                "checksum": {"algorithm": "sha256", "value": hashlib.sha256(data).hexdigest()},
            }
            validate(root, entry)
            (root / shard).write_bytes(b"[]")
            with self.assertRaisesRegex(ValueError, "checksum"):
                validate(root, entry)


if __name__ == "__main__":
    unittest.main()
