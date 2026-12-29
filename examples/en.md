## Abstract

Exchanging readings lets paired sensors estimate their initial mean, but a poor choice of weight can sustain oscillations. We derive a convergence criterion by tracking the difference between the readings. Each sensor gives the same fixed weight to its partner’s previous reading. The update preserves the sum and multiplies the difference by a constant factor. The readings converge to their initial mean whenever each sensor gives positive weight to its own reading and to its partner’s. This criterion identifies the weights that guarantee agreement.

## Introduction

Paired sensors can exchange data to estimate the mean of their initial readings. A useful update rule must bring both estimates to the same value.

Giving the readings equal weight yields their mean in a single step. This special case leaves the convergence range for other weights undetermined.

The sum and difference separate conservation of the mean from decay of the error. Under symmetric updates, each quantity obeys its own scalar recurrence.

In this paper, we prove a necessary and sufficient condition for convergence from any initial readings. Each sensor must give positive weight to its own reading and to its partner’s.

Section 2 defines the simultaneous update and proves conservation of the sum. Section 3 solves the difference recurrence and treats both endpoints. Section 4 gives the criterion for selecting the weight.

## Conclusion

In this paper, we showed that simultaneous symmetric updates preserve the initial mean. Let $a$ denote the weight assigned to the partner’s reading. Each step multiplies the difference by $1-2a$. All initial pairs converge to the mean exactly when $0<a<1$. Choosing $a=1/2$ eliminates the difference in one step.
