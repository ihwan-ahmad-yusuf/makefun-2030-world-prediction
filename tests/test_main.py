import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import main


class MainTests(unittest.TestCase):
    def test_writes_one_utf8_line_to_output_path(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            output_path = Path(directory) / "entry.txt"
            with patch.object(main, "OUTPUT_PATH", output_path):
                main.main()

            data = output_path.read_bytes()
            self.assertEqual(data.decode("utf-8").splitlines(), [main.ENTRY])
            self.assertTrue(data.endswith(b"\n"))

    def test_entry_is_one_line_within_character_limit(self) -> None:
        self.assertGreaterEqual(len(main.ENTRY), 1)
        self.assertLessEqual(len(main.ENTRY), 180)
        self.assertNotIn("\n", main.ENTRY)
        self.assertNotIn("\r", main.ENTRY)


if __name__ == "__main__":
    unittest.main()
