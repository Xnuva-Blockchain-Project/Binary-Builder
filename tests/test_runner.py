import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from core.runner import load_profile, commands, run

class FoundationTests(unittest.TestCase):
    def test_pin_and_required_options(self):
        p = load_profile("denzuve")
        self.assertEqual(len(p["commit"]), 40)
        self.assertIn("-DTAO_ENABLE_RANDOMX=ON", p["cmake_options"])
        self.assertIn("-DBUILD_TESTS=ON", p["cmake_options"])

    def test_plan(self):
        p = load_profile("denzuve")
        plan = commands(p, Path("/tmp/example"), 2)
        self.assertEqual(plan[1][-1], p["commit"])
        self.assertIn("--no-tests=error", plan[-1])
        self.assertIn("-DBUILD_GUI=ON", plan[3])

    def test_unknown_profile(self):
        with self.assertRaises(ValueError):
            load_profile("../other")

    def test_existing_workspace_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            with patch("core.runner.platform.system", return_value="Linux"), patch("core.runner.platform.machine", return_value="x86_64"), patch("core.runner.shutil.which", return_value="/usr/bin/tool"):
                with self.assertRaises(FileExistsError):
                    run(load_profile("denzuve"), Path(directory), 1)

if __name__ == "__main__":
    unittest.main()
