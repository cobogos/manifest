# SPDX-FileCopyrightText: The CobogOS contributors
# SPDX-License-Identifier: Apache-2.0
"""The manifest is well formed, its lock names exact commits, and the README describes what is ours."""
import re
import unittest
import xml.etree.ElementTree as xml
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class Manifest(unittest.TestCase):
    def test_the_lock_names_exact_commits(self):
        projects = list(xml.parse(ROOT / "lineage-24.0.lock.xml").iter("project"))
        self.assertGreater(len(projects), 1000)
        self.assertEqual([p.get("name") for p in projects if not re.fullmatch("[0-9a-f]{40}", p.get("revision") or "")], [])

    def test_no_two_repositories_go_to_one_place(self):
        ours = xml.parse(ROOT / "default.xml")
        removed = {p.get("name") for p in ours.iter("remove-project")}
        locked = [p for p in xml.parse(ROOT / "lineage-24.0.lock.xml").iter("project") if p.get("name") not in removed]
        paths = [p.get("path") or p.get("name") for p in [*locked, *ours.iter("project")]]
        self.assertEqual(sorted({p for p in paths if paths.count(p) > 1}), [])

    def test_the_readme_describes_every_repository_and_file_of_ours(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        names = [p.get("name") for p in xml.parse(ROOT / "default.xml").iter("project")] + [f.name for f in ROOT.glob("*.xml")] + ["tools/"]
        self.assertEqual([n for n in names if f"`{n}`" not in readme], [])


if __name__ == "__main__":
    unittest.main()
