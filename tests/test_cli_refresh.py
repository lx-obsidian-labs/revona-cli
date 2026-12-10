import unittest
from unittest.mock import patch

from click.testing import CliRunner

from agent.cli import cli


class RefreshCommandTests(unittest.TestCase):
    def test_refresh_reports_missing_environment_key_without_calling_provider(self):
        runner = CliRunner()
        with patch("agent.cli.ensure_dirs"), patch("agent.cli.load_config", return_value={}), patch(
            "agent.cli.refresh_models"
        ) as refresh_models:
            result = runner.invoke(cli, ["refresh"], env={"NVIDIA_API_KEY": ""})

        self.assertEqual(result.exit_code, 0)
        self.assertIn("NVIDIA_API_KEY not set", result.output)
        refresh_models.assert_not_called()


if __name__ == "__main__":
    unittest.main()
