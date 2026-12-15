import hashlib
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import review


class ReviewTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        review.git(self.root, "init", "-q")

    def test_patch_integrity(self):
        delta = review.PATCH.read_bytes()
        self.assertEqual(hashlib.sha256(delta).hexdigest(), review.PATCH_SHA)
        self.assertNotIn(b"GIT binary patch", delta)
        self.assertEqual(delta.count(b"diff --git a/"), 47)
        self.assertIn(b"diff --git a/tests/test_ledger_recovery.py ", delta)
        self.assertNotIn(b"test_ledger_adapter.py", delta)
        self.assertNotIn(b"diff --git a/LICENSE ", delta)

    def test_wrong_base_rejected(self):
        with patch("review.git", return_value=b"wrong"), self.assertRaisesRegex(ValueError, "revision"):
            review.review(self.root, "apply")

    def test_dirty_checkout_rejected(self):
        with (patch("review.git", side_effect=[review.BASE.encode(), b"private"]),
              self.assertRaisesRegex(ValueError, "Untracked")):
            review.review(self.root, "check")

    def test_invalid_index_rejected(self):
        with (patch("review.git", side_effect=[review.BASE.encode(), b"", b"", b"wrong"]),
              self.assertRaisesRegex(ValueError, "staged")):
            review.review(self.root, "reverse")

    def test_symlink_rejected(self):
        link = self.root / "example"
        link.symlink_to(review.PATCH)
        with patch("review.PATCH", link), self.assertRaisesRegex(ValueError, "regular"):
            review.review(self.root, "check")

    def test_modified_patch_rejected(self):
        path = self.root / "fixture"
        path.write_text("changed")
        with patch("review.PATCH", path), self.assertRaisesRegex(ValueError, "digest"):
            review.review(self.root, "apply")

    def test_complete_patch_roundtrip(self):
        # Exercise the actual Git parser, including a real staging and reversal.
        original = self.root / "fixture"
        original.write_text("baseline\n")
        review.git(self.root, "add", "fixture")
        review.git(self.root, "-c", "user.name=Foddix", "-c",
                   "user.email=231433166+Foddix@users.noreply.github.com", "commit", "-qm", "Synthetic fixture")
        base = review.git(self.root, "rev-parse", "HEAD").decode()
        before = review.git(self.root, "write-tree").decode()
        original.write_text("changed\n")
        delta = review.git(self.root, "diff") + b"\n"
        review.git(self.root, "add", "fixture")
        after = review.git(self.root, "write-tree").decode()
        review.git(self.root, "apply", "-R", "--index", "-", data=delta)
        with tempfile.TemporaryDirectory() as d:
            change = Path(d) / "fixture.patch"
            change.write_bytes(delta)
            with patch.multiple(review, PATCH=change, PATCH_SHA=hashlib.sha256(delta).hexdigest(),
                                BASE=base, PATCHED=after, ORIGINAL=before):
                self.assertEqual(review.review(self.root, "check"), before)
                self.assertEqual(review.review(self.root, "apply"), after)
                with self.assertRaises(ValueError):
                    review.review(self.root, "apply")
                self.assertEqual(review.review(self.root, "reverse"), before)
                self.assertEqual(original.read_text(), "baseline\n")
                original.write_text("user change\n")
                with self.assertRaises(ValueError):
                    review.review(self.root, "apply")
                self.assertEqual(original.read_text(), "user change\n")
