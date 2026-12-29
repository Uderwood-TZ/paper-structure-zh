import tempfile
import unittest
from pathlib import Path

import install


class OfflineInstall(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.agent = self.home / "AGENTS.md"
        self.old = b"\xef\xbb\xbf# Existing instructions\r\nKeep me."
        self.agent.write_bytes(self.old)
        (self.home / "config.toml").write_bytes(b"# unchanged\n")

    def test_round_trip(self):
        install.install(self.home)
        installed = self.agent.read_bytes()
        self.assertEqual(installed, self.old + install.global_block())
        install.install(self.home)
        install.install(self.home, "check")
        self.assertEqual(self.agent.read_bytes(), installed)
        self.agent.write_bytes(installed + b"\n# Later notes\n")
        install.install(self.home, "uninstall")
        self.assertEqual(self.agent.read_bytes(), self.old + b"\n# Later notes\n")
        self.assertEqual((self.home / "config.toml").read_bytes(), b"# unchanged\n")
        self.assertFalse(any((self.home / "skills").iterdir()))

    def test_modified_skills_are_not_removed(self):
        install.install(self.home)
        path = self.home / "skills/paper-structure-zh/SKILL.md"
        path.write_bytes(b"my edits")
        before = self.agent.read_bytes()
        with self.assertRaises(ValueError):
            install.install(self.home, "uninstall")
        self.assertEqual(path.read_bytes(), b"my edits")
        self.assertEqual(self.agent.read_bytes(), before)

    def test_dry_run_and_override(self):
        blank = self.home / "new"
        install.install(blank, "dry-run")
        self.assertFalse(blank.exists())
        (self.home / "AGENTS.override.md").write_bytes(b"other")
        with self.assertRaises(ValueError):
            install.install(self.home)
        self.assertEqual(self.old, self.agent.read_bytes())

    def test_edited_rules(self):
        install.install(self.home)
        updated = self.agent.read_bytes().replace(install.END, b"My notes\n" + install.END)
        self.agent.write_bytes(updated)
        with self.assertRaises(ValueError):
            install.install(self.home)
        self.assertEqual(updated, self.agent.read_bytes())

    def test_existing_skill(self):
        path = self.home / "skills/paper-structure-zh"
        path.mkdir(parents=True)
        (path / "notes").write_bytes(b"local")
        with self.assertRaises(ValueError):
            install.install(self.home)
        self.assertEqual(self.agent.read_bytes(), self.old)
        self.assertEqual((path / "notes").read_bytes(), b"local")

    def test_unrelated_skills_and_rules(self):
        path = self.home / "skills" / "other" / "SKILL.md"
        path.parent.mkdir(parents=True)
        path.write_bytes(b"keep this")
        install.install(self.home)
        install.install(self.home, "uninstall")
        self.assertEqual(path.read_bytes(), b"keep this")
        self.assertEqual(self.agent.read_bytes(), self.old)


if __name__ == "__main__":
    unittest.main()
