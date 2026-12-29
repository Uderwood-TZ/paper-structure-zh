## Abstract

Two sensors can estimate the mean of their readings by exchanging data, but a large update weight can cause persistent oscillations. We derive a convergence criterion by tracking the difference between the readings. At each step, each sensor assigns weight $a$ to the other sensor’s previous reading and keeps weight $1-a$ on its own. The sum stays constant and the difference acquires a factor of $1-2a$ at each step. All pairs converge to the initial mean for $0<a<1$, whereas at $a=1$ unequal readings simply trade places. The criterion gives the full range of weights that guarantee agreement for this pair of sensors.

## Introduction

Two sensors exchanging data can each estimate the mean of their initial readings. A useful update rule must bring both estimates to the same value.

Giving the two readings equal weight yields their mean in a single step. This special case leaves the convergence range for other weights undetermined.

The sum and difference separate conservation of the mean from decay of the error. Under symmetric updates, each quantity obeys its own scalar recurrence.

In this paper, we use these recurrences to prove that a weight in $[0,1]$ guarantees convergence to the initial mean for every pair of readings exactly when $0<a<1$.

Section 2 defines the simultaneous update and proves conservation of the sum. Section 3 solves the difference recurrence and treats both endpoints. Section 4 summarizes the criterion for selecting the weight.

## Conclusion

In this paper, we showed that simultaneous symmetric updates conserve the mean of two readings and multiply their difference by $1-2a$ at each step. All initial pairs reach agreement in the limit exactly when $0<a<1$. Choosing $a=1/2$ eliminates the difference in one step.
