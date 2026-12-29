import runpy
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
check = runpy.run_path(str(ROOT / "skills/paper-structure-zh/scripts/check_structure.py"))["inspect"]
en = (ROOT / "examples/en.md").read_text(encoding="utf-8")
zh = (ROOT / "examples/zh.md").read_text(encoding="utf-8")


class Structure(unittest.TestCase):
    def test_examples(self):
        for text in (en, zh, en.replace("large", "large, e.g. 1.0,"),
                     en.replace("simple", "basic").replace("a large", "a sufficiently large")):
            self.assertEqual(check(text), [])

    def test_sentence_count(self):
        for text in (zh.replace("。", "，", 1), en.replace(". We", ", we", 1),
                     zh.replace("\n\n## 引言", "多余的一句。\n\n## 引言"),
                     en.replace("\n\n## Introduction", " Incomplete\n\n## Introduction")):
            self.assertTrue(any("6 complete" in e for e in check(text)))

    def test_openings(self):
        self.assertEqual(len(check(en.replace("In this paper,", "Here,"))), 2)
        self.assertEqual(len(check(zh.replace("In this paper,", "In this paper，"))), 2)
        self.assertEqual(len(check(en.replace("In this paper,", "In this paper, ..."))), 2)

    def test_boundaries(self):
        for text in (zh + "\n额外一段。", zh.replace("## 结论", "## 讨论"),
                     en.replace("\n\nGiving", "\nGiving"), zh + "\n## 引言\n",
                     zh.replace("。本文", "。\n\n本文")):
            self.assertTrue(check(text))

    def test_question_marks_anywhere(self):
        self.assertEqual(len(check("# Why?\n" + zh + "\n## 讨论\n为什么？")), 2)
