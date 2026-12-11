import importlib.machinery
import importlib.util
from pathlib import Path
import unittest

BIN_PATH = Path(__file__).resolve().parents[1] / "bin" / "opencode-auto"
loader = importlib.machinery.SourceFileLoader("opencode_auto", str(BIN_PATH))
spec = importlib.util.spec_from_loader("opencode_auto", loader)
oa = importlib.util.module_from_spec(spec)
loader.exec_module(oa)


class TestOpenCodeAuto(unittest.TestCase):
    def test_credit_and_limit_detection(self):
        samples = [
            "Error: 402 Insufficient credits",
            "429 Too Many Requests: rate limit exceeded",
            "RESOURCE_EXHAUSTED: exceeded your current quota",
            "You've used today's free messages. They reset at 2:15 AM",
            "Upgrade to OpenCode Go",
        ]
        for s in samples:
            self.assertTrue(oa.looks_like_credit_or_limit_error(s), f"Missed: {s}")

        self.assertFalse(oa.looks_like_credit_or_limit_error("def solve(x): return x * 2"))

    def test_pool_regex(self):
        self.assertTrue(oa.OPENCODE_POOL_RE.search("You've used today's free messages."))
        self.assertTrue(oa.OPENCODE_POOL_RE.search("Upgrade to OpenCode Go"))

    def test_build_commands(self):
        cmd = oa.build_run_cmd("opencode/deepseek-v4.1-flash-free", ["--auto"], ["hi"])
        self.assertEqual(cmd, ["opencode", "run", "-m", "opencode/deepseek-v4.1-flash-free", "--auto", "hi"])

        tui = oa.build_tui_cmd("google/gemma-4-31b-it", [])
        self.assertEqual(tui, ["opencode", "--standalone"])


if __name__ == "__main__":
    unittest.main()
