# Research manuscript structure

Apply these defaults to research writing in Chinese or English alongside the existing academic workflow, including academic-humanizer when installed. Follow explicit instructions and binding venue requirements first. Keep local edits local. For a review, report issues without rewriting the manuscript. Do not impose this structure on correspondence or rebuttals.

## Evidence and scope

Trace each result to definitions, assumptions and supporting steps. Distinguish proof from numerical evidence and conjecture. Flag missing support outside the manuscript. Preserve existing citations. During the current drafting stage, add no literature citations, placeholders, bibliography or literature discussion. When the author requests the literature stage, check sources before integrating them. Keep necessary internal references to equations, figures, sections and supplements throughout.

## Abstract

Write exactly six sentences in one paragraph. **Omit specific numerical values**, including exact counts, parameter choices, intervals, numerical thresholds, percentages, sample sizes, error estimates and factors. Spelling out a number or encoding it in a formula still gives its value. State the relationship, direction, mechanism or qualitative limits instead. Preserve the precise values in the body or supplement. Do not change the strength of the evidence.

1. Explain why the subject matters and identify the obstacle and its consequence.
2. State the objective and the overall approach.
3. Describe the setup or essential step.
4. Give the principal finding in words.
5. State a check, another result or a condition on the finding without numerical detail.
6. Explain what the result enables.

## Introduction

Write five paragraphs in declarative prose. Keep all formulas out of the introduction, including inline expressions. Describe physical quantities in words and place their formal definitions in the body.

1. Explain the scientific value and the effect of the current limitation.
2. Use established facts in the supplied material or a direct special case to identify the gap. Defer literature discussion for now. When enabled, give prior work due credit using verified sources.
3. Explain which property of the method addresses the obstacle and why. Only claim novelty with evidence.
4. Start with the exact text `In this paper,`. State the method, contribution, evidence, conditions and significance.
5. Describe what each subsequent main section does and establishes in the actual order, including the conclusion when present. Keep section references. Never invent a section.

## Conclusion

Write one paragraph starting with `In this paper,`. Connect the objective and method to the strongest finding, its conditions and concrete value. Introduce no new findings. Both required openings use the capital I and an ASCII comma followed by prose. Keep them in Chinese drafts unless instructed otherwise.

## Derivations and prose

- Define every physical quantity at first use. Identify what it measures and its symbol, units, sign, normalization or domain as needed. Keep a consistent mapping of symbols, indices and conventions across the main text and supplement. Expand each abbreviation independently on first use in the abstract, main text including the introduction, and supplementary material. Use the form `full term(ABBR)` with no intervening space.
- Derive results from definitions. Show substitutions and expand long expressions term by term, including factors, cross terms, sums and boundary contributions. State why terms cancel. Refer to earlier formulas by number and display only new steps. Prefer explicit mathematics with short explanations.
- Give complete proofs. Check dependencies across both documents for circular reasoning. Test both directions of equivalences, nonzero divisors, limits, degeneracies and boundary cases. Substitute results back and check dimensions where relevant. Numerical checks can support a proof but cannot supply a missing step. Repair gaps or narrow the conclusion.
- Use conventional mathematical notation. Replace computer algebra syntax with standard derivatives, indices, sums and fractions. Give the derivation directly without attributing an identity to software. Keep numerical results identifiable as numerical evidence.
- Write short declarative sentences with familiar words. Remove lines whose sole function is to ward off objections, including boilerplate such as “It does not ...” and “We do not claim ...”. State real limitations positively. Avoid rhetorical questions, long comma lists, semicolon chains and parallel slogans. Start each section and subsection with substance. Omit routine previews and closing recaps. Keep the requested introduction roadmap and final conclusion. Leave filenames out of reader-facing text.

## LaTeX conventions

Use amsmath. Preserve the spelling and case of existing labels. Give each new object a unique label. Use the following forms within one numbering system, including source fragments compiled together.

| Target | Source | Example output |
| --- | --- | --- |
| One equation | `Eq.\eqref{eq:a}` | Eq.(a) |
| Inclusive range | `Eqs.\eqref{eq:first}-\eqref{eq:last}` | Eqs.(1)-(10) |
| Two separate equations | `Eq.\eqref{eq:a} and Eq.\eqref{eq:b}` | Eq.(a) and Eq.(b) |
| Main figure | `Fig.\ref{fig:setup}` | Fig.1 |

Use the full singular prefix twice for separate equations. Avoid “Equations” before numbers and the shortened “Eqs.(a) and (b)”. Order figures by first use and match their captions. Place each figure label after its caption. Use normal label references for sections and tables.

For references **between independently numbered main and supplementary TeX documents**, type the final printed number directly, for example `Eq.(S3) in the Supplementary Material` or `Eq.(4) in the main text`. Use the same range and pair conventions. Never use a cross-document `\eqref`. Recompile both documents until stable and check the target content and final number in both directions after every renumbering. Never guess missing numbers.

Use `\begin{equation} ... \end{equation}` for every centered display. Fit each equation on one line when the actual A4 column and equation tag permit. If necessary, nest `aligned` or `split` and make the fewest useful breaks. Keep font size, margins and intermediate terms intact. Inspect the printed pages for overflow, collisions and broken references.

## Final pass

Check the six sentences, five paragraphs, one paragraph and both exact openings. Confirm that the abstract omits specific values and the introduction contains no formulas. Compare every claim with the main results. Verify definitions, mathematical dependencies and all references.

The [Markdown checker](../scripts/check_structure.py) and [TeX checker](../scripts/check_tex.py) flag surface patterns. They cannot assess every number written in words, citation validity, symbol meanings, mathematical correctness or the actual typeset width.
