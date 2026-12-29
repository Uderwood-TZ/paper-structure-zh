import runpy
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
tex = runpy.run_path(str(ROOT / "skills/paper-structure-zh/scripts/check_tex.py"))
check = tex["inspect"]
main = (ROOT / "examples/tex/main.tex").read_text(encoding="utf-8")
sm = (ROOT / "examples/tex/supplement.tex").read_text(encoding="utf-8")


class SourceCheck(unittest.TestCase):
    def test_pair(self):
        self.assertEqual(check(main, False, {"S1", "S2", "S3", "S4"}), [])
        self.assertEqual(check(sm, True, {str(k) for k in range(1, 12)}), [])

    def test_numbering(self):
        for wrong in [r"Eq.(3)", r"Equations \eqref{eq:balance}",
                      r"Eqs.\eqref{eq:balance} and (2)", r"Eqs.(S1) and (S3)",
                      r"Eq.\eqref{eq:balance}-\eqref{eq:time}",
                      r"Eq.\ref{eq:balance}", r"Eq.\eqref{missing}"]:
            self.assertTrue(check(main.replace(r"Eq.\eqref{eq:balance}", wrong)), wrong)
        ok = r"Eqs.\eqref{eq:energy}-\eqref{eq:temps}"
        self.assertFalse(check(main.replace(r"Eq.\eqref{eq:balance}", ok)))

    def test_aux_detection(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "supplement.tex"
            self.assertIsNone(tex["numbers"](path, sm))
            aux = path.with_suffix(".aux")
            aux.write_text(r"\newlabel{eq:production}{{S3}{1}}" + "\n"
                           + r"\newlabel{fig:setup}{{S7}{1}}", encoding="utf-8")
            ids = tex["numbers"](path, sm)
            self.assertEqual(ids, {"S3"})
            self.assertFalse(check(main, False, ids))
            self.assertTrue(check(main.replace("Eq.(S3)", "Eq.(S7)"), False, ids))

    def test_independent_label_spaces(self):
        self.assertTrue(check(sm.replace("Eq.(3)", r"Eq.\eqref{eq:balance}"), True))
        self.assertTrue(check(sm.replace("Eq.(3)", "Eq.(S2)"), True))
        self.assertTrue(check(sm.replace(r"\label{eq:rate}", r"\label{eq:entropy}"), True))

    def test_displays(self):
        for display in (r"\[x\]", r"$$x$$", r"\begin{align}x\end{align}",
                        r"\begin{equation*}x\end{equation*}"):
            self.assertTrue(check(display, True))
        self.assertFalse(check(r"Title\\[3pt]Subtitle", True))

    def test_draft_rules(self):
        for bad in ("It does not imply this.", "We do not claim that.", "See data.tex.",
                    "Figure 1", "Fig. 1", "Why now?"):
            self.assertTrue(check(bad, True))
        self.assertFalse(check(r"\includegraphics{figure.pdf} % Figure 1", True))
        self.assertTrue(check(main.replace("Heat exchange", "Heat exchange at 300 K")))
        self.assertTrue(check(main.replace("The time needed", "The time $t$ needed")))

    def test_intro_structure(self):
        self.assertTrue(check(main.replace("In this paper,", "Here,")))
        self.assertTrue(check(main.replace("In an isolated pair", "Another paragraph.\n\nIn an isolated pair")))
