"""Ensure the live image lane uses the shared PNG proof implementation."""

from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = ROOT / ".github" / "workflows" / "engine-live.yml"


class TestImageProofBlock(unittest.TestCase):
    def test_one_shot_image_step_uses_shared_png_proof_tool(self) -> None:
        workflow = WORKFLOW.read_text(encoding="utf-8")
        start = workflow.index("      - name: 生成一张小图")
        end = workflow.index("      - name: 起常驻 sd-server", start)
        step = workflow[start:end]
        self.assertIn(
            "python3 tools/png_proof.py --png out.png --steps 3 --size 256x256",
            step,
        )
        self.assertNotIn("struct.unpack", step)

    def test_workflow_runs_when_proof_tool_or_tests_change(self) -> None:
        workflow = WORKFLOW.read_text(encoding="utf-8").split("jobs:", 1)[0]
        for path in (
            '"tools/png_proof.py"',
            '"tests/test_png_proof.py"',
            '"tests/test_image_proof_block.py"',
        ):
            self.assertIn(path, workflow)


if __name__ == "__main__":
    unittest.main()
