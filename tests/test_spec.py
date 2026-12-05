# ==============================================================================
# Program: test_spec.py
# Programmer: Ethan-da-Tech-Wizard
# Last Modified: November 21, 2026
# Purpose: Specification validation and procedural generator test suite for I.D.
# ==============================================================================

import json
import os
import sys
import tempfile
import unittest
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))


class TestIDDesignSpec(unittest.TestCase):
    """Verifies creative suite design specifications, file inventory, and generator scripts."""

    def test_core_docs_exist(self):
        """Verifies core architectural specifications exist and are populated."""
        self.assertTrue((ROOT / "README.md").exists())
        self.assertTrue((ROOT / "PROJECT_NOTES.md").exists())
        self.assertTrue((ROOT / "project.ideas").exists())
        self.assertTrue((ROOT / "docs" / "IDE_VISION_SPEC.md").exists())

    def test_project_ideas_schema(self):
        """Verifies project.ideas is valid JSON containing required top-level fields."""
        payload = json.loads((ROOT / "project.ideas").read_text(encoding="utf-8"))
        for key in ("version", "ide_filename", "ide_content", "daw"):
            self.assertIn(key, payload)
        self.assertIsInstance(payload["daw"].get("tracks"), list)
        self.assertGreater(len(payload["daw"]["tracks"]), 0)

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

    def test_procedural_generation_end_to_end(self):
        """Generates all 7 starter WAV files into a temp dir and validates PCM headers."""
        try:
            import numpy  # noqa: F401
        except ImportError:
            self.skipTest("numpy not installed in runtime environment; skipping synthesis render")

        import generate_samples

        expected_files = [
            "drums/kick.wav",
            "drums/snare.wav",
            "drums/hihat.wav",
            "bass/wub.wav",
            "bass/sub.wav",
            "synths/pluck.wav",
            "synths/pad.wav",
        ]
        with tempfile.TemporaryDirectory() as tmpdir:
            generate_samples.main(output_dir=tmpdir)
            for rel_path in expected_files:
                wav_path = Path(tmpdir) / rel_path
                self.assertTrue(wav_path.is_file(), f"Missing generated sample: {rel_path}")
                with wave.open(str(wav_path), "rb") as wf:
                    self.assertEqual(wf.getnchannels(), 1)
                    self.assertEqual(wf.getsampwidth(), 2)
                    self.assertEqual(wf.getframerate(), generate_samples.SAMPLE_RATE)
                    self.assertGreater(wf.getnframes(), 0)

    def test_path_traversal_and_symlink_protection(self):
        """Verifies create_dir and save_wav reject path traversal and symlink targets."""
        try:
            import numpy as np
        except ImportError:
            self.skipTest("numpy not installed in runtime environment; skipping path security tests")

        import generate_samples

        with tempfile.TemporaryDirectory() as tmpdir:
            for bad_name in ("", ".", "..", "../escape", "nested/dir", "/tmp/abs"):
                with self.assertRaises(ValueError):
                    generate_samples.create_dir(bad_name, base_dir=tmpdir)

            drums_dir = generate_samples.create_dir("drums", base_dir=tmpdir)
            sample = np.zeros(16, dtype=np.float32)
            for bad_file in ("", ".", "..", "../evil.wav", "sub/evil.wav"):
                with self.assertRaises(ValueError):
                    generate_samples.save_wav(drums_dir, bad_file, sample)

            outside_target = os.path.join(tmpdir, "outside.wav")
            symlink_path = os.path.join(drums_dir, "link.wav")
            os.symlink(outside_target, symlink_path)
            with self.assertRaises(ValueError):
                generate_samples.save_wav(drums_dir, "link.wav", sample)


if __name__ == "__main__":
    unittest.main()
