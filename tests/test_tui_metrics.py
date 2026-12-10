import unittest

from agent.tui import EngineeringPulse


class EngineeringPulseTests(unittest.TestCase):
    def test_unmeasured_metrics_do_not_appear_as_successes(self):
        rendered = EngineeringPulse().render()

        self.assertIn("Health   Not measured", rendered)
        self.assertIn("Build    ", rendered)
        self.assertIn("Not run", rendered)
        self.assertIn("Tests    Not measured", rendered)
        self.assertIn("Coverage Not measured", rendered)
        self.assertIn("Risk     Not assessed", rendered)
        self.assertNotIn("100%", rendered)
        self.assertNotIn("PASS", rendered)


if __name__ == "__main__":
    unittest.main()
