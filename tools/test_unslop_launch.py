import subprocess
import unittest
from unittest.mock import patch

import unslop_launch as launcher


class LauncherTests(unittest.TestCase):
    @patch("unslop_launch.subprocess.run")
    @patch("unslop_launch.shutil.which", return_value="/tools/skills")
    def test_update_scope(self, which, run):
        launcher.refresh()
        self.assertEqual(run.call_args.args[0][1:],
                         ["update", "unslop-ui", "-g", "--source", "BRANDZ0/agent-skills", "-y"])
        self.assertEqual(run.call_args.kwargs["stdin"], subprocess.DEVNULL)
        self.assertTrue(run.call_args.kwargs["check"])

    @patch("unslop_launch.sys.argv", ["launch", "--", "agent", "--prompt", "a b"])
    @patch("unslop_launch.subprocess.call", return_value=7)
    @patch("unslop_launch.refresh", side_effect=OSError("offline"))
    @patch("unslop_launch.sys.stderr")
    def test_offline(self, stderr, refresh, call):
        self.assertEqual(launcher.main(), 7)
        call.assert_called_once_with(["agent", "--prompt", "a b"])

    @patch("unslop_launch.shutil.which", return_value=None)
    @patch("unslop_launch.subprocess.run")
    def test_no_implicit_install(self, run, which):
        with self.assertRaises(FileNotFoundError):
            launcher.refresh()
        run.assert_not_called()
