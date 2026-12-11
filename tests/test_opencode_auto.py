import importlib.machinery
import importlib.util
from pathlib import Path
import tempfile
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
            "ECONNREFUSED 127.0.0.1:4000",
        ]
        for s in samples:
            self.assertTrue(oa.looks_like_credit_or_limit_error(s), f"Missed: {s}")
        self.assertFalse(oa.looks_like_credit_or_limit_error("def solve(x): return x * 2"))

    def test_side_provider_config_and_cmd(self):
        cfg = oa.build_side_provider_config("litellm/coding-auto", {"LITELLM_MASTER_KEY": "sk-test"})
        self.assertIsNotNone(cfg)
        self.assertEqual(cfg["provider"]["litellm"]["options"]["baseURL"], "http://127.0.0.1:4000/v1")

        direct = oa.build_side_provider_config("groq/llama-3.3-70b-versatile", {"GROQ_API_KEY": "gsk_123"})
        self.assertIsNotNone(direct)
        self.assertEqual(direct["provider"]["groq"]["options"]["apiKey"], "gsk_123")

        cmd = oa.build_run_cmd("omniroute/auto", [], ["hello"])
        self.assertIn("--standalone", cmd)

    def test_vault_roundtrip(self):
        with tempfile.TemporaryDirectory() as td:
            old_vf, old_vk = oa.VAULT_FILE, oa.VAULT_KEY_FILE
            try:
                oa.VAULT_FILE = Path(td) / "vault.json"
                oa.VAULT_KEY_FILE = Path(td) / "vault.key"
                oa.save_vault({"GROQ_API_KEY": "gsk_secret", "HF_TOKEN": "hf_secret"})
                loaded = oa.load_vault()
                self.assertEqual(loaded["GROQ_API_KEY"], "gsk_secret")
                self.assertEqual(loaded["HF_TOKEN"], "hf_secret")
            finally:
                oa.VAULT_FILE, oa.VAULT_KEY_FILE = old_vf, old_vk


if __name__ == "__main__":
    unittest.main()
