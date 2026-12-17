"""Temporary CI failure-path verification; never merge this test into main."""
from unittest import TestCase

class PipelineGateDemo(TestCase):
    def test_intentional_failure_blocks_ci(self):
        self.fail("Intentional failure for CI gate verification")
