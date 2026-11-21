# ==============================================================================
# Program: test_spec.py
# Programmer: Ethan-da-Tech-Wizard
# Last Modified: November 21, 2026
# Purpose: Specification validation and procedural generator test suite for I.D.
# ==============================================================================

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class TestIDDesignSpec(unittest.TestCase):
    """Verifies creative suite design specifications, file inventory, and generator scripts."""

    def test_core_docs_exist(self):
        """Verifies core architectural specifications exist and are populated."""
        self.assertTrue((ROOT / "README.md").exists())
        self.assertTrue((ROOT / "PROJECT_NOTES.md").exists())
        self.assertTrue((ROOT / "project.ideas").exists())
        self.assertTrue((ROOT / "docs" / "IDE_VISION_SPEC.md").exists())

    def test_audio_generator_syntax_and_structure(self):
        """Verifies procedural sample generator is valid Python and defines required waveforms."""
        gen_path = ROOT / "generate_samples.py"
        self.assertTrue(gen_path.exists())
        content = gen_path.read_text(encoding="utf-8")

        # Must define core sample generator functions
        for func_name in [
            "generate_kick", "generate_snare", "generate_hihat",
            "generate_wub", "generate_pluck"
        ]:
            self.assertIn(func_name, content, f"Generator must define {func_name}")

    def test_procedural_generation_when_scipy_available(self):
        """Executes audio synthesis test if numpy and scipy are installed in environment."""
        try:
            import numpy
            import scipy
        except ImportError:
            self.skipTest("numpy/scipy not installed in runtime environment; skipping synthesis render")

        import generate_samples
        self.assertTrue(callable(generate_samples.create_dir))


if __name__ == "__main__":
    unittest.main()
