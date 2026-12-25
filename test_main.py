import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import main


class EntryTests(unittest.TestCase):
    def test_exact_entry_and_length(self):
        self.assertEqual(main.ENTRY, 'Toast bun; smash 45g 80/20 beef thin on hot griddle, salt+pepper, flip, melt American cheese; 2:1 ketchup:mustard, rehydrated onion, 2 pickles; wrap to steam.')
        self.assertEqual(len(main.ENTRY), 158)
        self.assertLessEqual(len(main.ENTRY), 160)
        self.assertEqual(main.validate_entry(main.ENTRY), main.ENTRY)

    def test_classic_beats_present(self):
        for beat in ("45g 80/20 beef", "salt+pepper",
                     "American cheese", "2:1 ketchup:mustard",
                     "rehydrated onion", "2 pickles", "wrap to steam"):
            self.assertIn(beat, main.ENTRY)

    def test_rejects_bad_shapes(self):
        bad_entries = [
            "",
            "   ",
            "x" * 161,
            " " + main.ENTRY,
            main.ENTRY + " ",
            '"' + main.ENTRY + '"',
            main.ENTRY.replace("pickles", "relish"),  # not the classic
            main.ENTRY.replace("American cheese", "cheese"),
        ]
        for bad in bad_entries:
            with self.subTest(bad=bad[:60]):
                with self.assertRaises(ValueError):
                    main.validate_entry(bad)

    def test_write_and_readback_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "nested", "entry.txt")
            self.assertEqual(main.write_entry(path), main.ENTRY)
            with open(path, "rb") as handle:
                raw = handle.read()
            self.assertEqual(raw, main.ENTRY.encode("utf-8"))
            self.assertFalse(raw.endswith(b"\n"))


if __name__ == "__main__":
    unittest.main()
