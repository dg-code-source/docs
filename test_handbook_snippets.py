#!/usr/bin/env python3
"""Executable smoke tests for standalone Python helpers in llm-extended-handbook.md."""
from __future__ import annotations

import ast
import importlib.util
import tempfile
import unittest
from pathlib import Path

import verify_handbook

ROOT = Path(__file__).resolve().parent
HANDBOOK_PATH = ROOT / "llm-extended-handbook.md"
HAS_TORCH = importlib.util.find_spec("torch") is not None


def load_handbook_functions(target_names: set[str]) -> dict[str, object]:
    """Extract and compile named top-level functions from llm-extended-handbook.md."""
    text = HANDBOOK_PATH.read_text(encoding="utf-8")
    ns: dict[str, object] = {}
    for _, src in verify_handbook.python_blocks(text):
        tree = ast.parse(src)
        defs = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in target_names]
        if not defs:
            continue
        imports_and_assigns = [
            n for n in tree.body if isinstance(n, (ast.Import, ast.ImportFrom, ast.Assign))
        ]
        mod = ast.Module(body=imports_and_assigns + defs, type_ignores=[])
        ast.fix_missing_locations(mod)
        exec(compile(mod, "<handbook-snippet>", "exec"), ns)
    missing = target_names - set(ns)
    if missing:
        raise AssertionError(f"Functions not found in handbook: {sorted(missing)}")
    return ns


class TestHandbookSnippets(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.funcs = load_handbook_functions(
            {
                "wilson_ci",
                "recall_at_k",
                "mrr_at_k",
                "ndcg_at_k",
                "normalize_text",
                "fit_context",
                "rlm_map_reduce_chunks",
                "authorize_tool_call",
                "pass_at_k",
            }
        )

    def test_rlm_map_reduce_chunks(self) -> None:
        fn = self.funcs["rlm_map_reduce_chunks"]
        res = fn(
            "abcdefghij",
            chunk_chars=4,
            max_calls=3,
            sub_llm_fn=lambda i, c: f"{i}:{c}",
            reduce_fn=lambda parts: "|".join(parts),
        )
        self.assertEqual(res, "0:abcd|1:efgh|2:ij")
        with self.assertRaises(ValueError):
            fn("abcdefghij", chunk_chars=2, max_calls=3, sub_llm_fn=lambda i, c: c, reduce_fn=list)

    def test_pass_at_k(self) -> None:
        fn = self.funcs["pass_at_k"]
        self.assertAlmostEqual(fn(20, 3, 1), 0.15)
        self.assertEqual(fn(10, 8, 3), 1.0)

    def test_authorize_tool_call(self) -> None:
        fn = self.funcs["authorize_tool_call"]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            allowed_file = root / "doc.txt"
            allowed_file.write_text("ok", encoding="utf-8")
            self.assertEqual(fn("read_file", {"path": "doc.txt"}, "u1", doc_root=tmp), (True, "ok"))
            ok, _ = fn("read_file", {"path": "../etc/passwd"}, "u1", doc_root=tmp)
            self.assertFalse(ok)
            ok_cmd, _ = fn("exec_shell", {}, "u1", doc_root=tmp)
            self.assertFalse(ok_cmd)
            self.assertEqual(fn("search_docs", {"query": "rag"}, "u1", doc_root=tmp), (True, "ok"))

    def test_fit_context(self) -> None:
        class CharTokenizer:
            def encode(self, text: str, add_special_tokens: bool = False) -> list[str]:
                return list(text)

            def decode(self, ids: list[str]) -> str:
                return "".join(ids)

        fn = self.funcs["fit_context"]
        chosen = fn(
            [(1, "sys", "system"), (2, "rag", "evidence")],
            CharTokenizer(),
            max_input_tokens=10,
        )
        self.assertEqual(chosen, {"sys": "system"})

    def test_retrieval_and_eval_metrics(self) -> None:
        self.assertAlmostEqual(self.funcs["recall_at_k"](["b", "a", "c"], {"a", "c"}, 2), 0.5)
        self.assertAlmostEqual(self.funcs["mrr_at_k"](["b", "a", "c"], {"a", "c"}, 3), 0.5)
        self.assertGreater(self.funcs["ndcg_at_k"](["a", "b"], {"a": 2.0, "b": 1.0}, 2), 0.9)
        lo, hi = self.funcs["wilson_ci"](50, 100)
        self.assertTrue(0.35 < lo < 0.5 < hi < 0.65)
        self.assertEqual(self.funcs["normalize_text"]("e\u0301", form="NFC"), "\u00e9")

    def test_split_sync(self) -> None:
        self.assertEqual(verify_handbook.check_split_sync(ROOT), [])

    @unittest.skipUnless(HAS_TORCH, "PyTorch is not installed in this environment")
    def test_torch_rl_and_eaft_snippets(self) -> None:
        import torch

        funcs = load_handbook_functions({"dr_grpo_advantages", "dapo_active_mask", "eaft_token_loss"})
        rewards = torch.tensor([[1.0, 1.0, 0.0, 0.0], [1.0, 1.0, 1.0, 1.0]])
        adv = funcs["dr_grpo_advantages"](rewards)
        self.assertEqual(tuple(adv.shape), (2, 4))
        self.assertTrue(torch.allclose(adv[1], torch.zeros(4)))
        mask = funcs["dapo_active_mask"](rewards)
        self.assertEqual(mask.tolist(), [True, False])

        logits = torch.randn(2, 5, 16)
        labels = torch.tensor([[1, 2, 3, 4, -100], [2, 3, 4, 5, 6]])
        loss = funcs["eaft_token_loss"](logits, labels, top_k=8)
        self.assertEqual(loss.ndim, 0)
        self.assertGreater(float(loss), 0.0)


if __name__ == "__main__":
    unittest.main()
