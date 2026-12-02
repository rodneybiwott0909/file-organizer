import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from organizer import category_for, organize, unique_target


class OrganizerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def test_category_detection(self):
        self.assertEqual(category_for(Path("a.PNG")), "Images")
        self.assertEqual(category_for(Path("a.xyz")), "Other")

    def test_moves_files(self):
        (self.dir / "cv.pdf").write_text("x")
        (self.dir / "pic.jpg").write_text("x")
        summary = organize(self.dir)
        self.assertEqual(summary, {"Documents": 1, "Images": 1})
        self.assertTrue((self.dir / "Documents" / "cv.pdf").exists())

    def test_dry_run_changes_nothing(self):
        (self.dir / "cv.pdf").write_text("x")
        organize(self.dir, dry_run=True)
        self.assertTrue((self.dir / "cv.pdf").exists())

    def test_no_overwrite_on_name_clash(self):
        (self.dir / "Documents").mkdir()
        (self.dir / "Documents" / "cv.pdf").write_text("old")
        (self.dir / "cv.pdf").write_text("new")
        organize(self.dir)
        self.assertEqual((self.dir / "Documents" / "cv.pdf").read_text(), "old")
        self.assertEqual((self.dir / "Documents" / "cv (1).pdf").read_text(), "new")

    def test_invalid_folder(self):
        with self.assertRaises(NotADirectoryError):
            organize(self.dir / "missing")


if __name__ == "__main__":
    unittest.main()
