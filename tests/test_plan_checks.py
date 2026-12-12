import json
from pathlib import Path
import subprocess
import sys
import unittest

SKILL = Path(__file__).resolve().parents[1] / "skill/agent-skill-publisher"
sys.path.insert(0, str(SKILL / "scripts"))
from plan_checks import plan

EXAMPLE = SKILL / "assets/checks.example.json"


class PlanTest(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(EXAMPLE.read_text(encoding="utf-8"))

    def add(self, index, outcome="passed"):
        cell = plan(self.data)["queue"][index]
        runs = self.data["runs"]
        runs.append({key: cell[key] for key in ("case", "entry", "fingerprint")})
        runs[-1].update(id=str(len(runs)), build="a", evidence="fixture", outcome=outcome)

    def test_last_result_wins_and_is_not_double_counted(self):
        self.add(0, "failed")
        self.add(0)
        result = plan(self.data)
        self.assertEqual((result["total"], result["scored"], len(result["passed"])), (4, 1, 1))
        self.data["runs"].append(dict(self.data["runs"][-1], id="3", outcome="blocked"))
        self.assertEqual(plan(self.data)["scored"], 0)

    def test_impact_and_missing_dependencies(self):
        for _ in range(4):
            self.add(0)
        self.data["cases"][0]["priority"] = 9
        self.assertEqual(plan(self.data)["queue"], [])
        self.data["entries"]["expert"] = "new"
        self.assertEqual([r["entry"] for r in plan(self.data)["queue"]], ["expert"] * 2)
        self.data["inputs"]["policy"] = None
        self.assertEqual(plan(self.data)["counts"], {"passed": 1, "blocked": 2, "retest": 1})
        self.data["inputs"]["policy"] = "new"
        self.assertEqual(plan(self.data)["counts"]["retest"], 3)
        self.data["cases"][1]["question"] += "补问"
        self.assertEqual(plan(self.data)["counts"], {"retest": 4})

    def test_reject_duplicate_observation_and_unknown_source(self):
        self.add(0)
        self.data["runs"] *= 2
        with self.assertRaises(ValueError):
            plan(self.data)
        self.data["runs"].pop()
        del self.data["inputs"]["policy"]
        with self.assertRaises(KeyError):
            plan(self.data)

    def test_cli_distinguishes_open_work_from_invalid_file(self):
        for path, expected in ((EXAMPLE, 1), (EXAMPLE.parent / "absent", 2)):
            proc = subprocess.run([sys.executable, str(SKILL / "scripts/plan_checks.py"),
                                   str(path), "--require-pass"], capture_output=True)
            self.assertEqual(proc.returncode, expected)
