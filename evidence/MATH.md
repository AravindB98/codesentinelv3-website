# The arithmetic behind every number

Author: Aravind Balaji. Course: INFO 7375, Computational Skepticism for AI, Northeastern University.

This page says how each rate in the project is computed, where the code is, which published source the formula comes from, and which test
recomputes it. No number on this page is typed: each one is filled in from a record by `scripts/claims.py`, and `tests/test_math.py`
recomputes every rate in every record from its raw counts.

## 1. What is counted

A scanner looks at a labelled item (a benchmark file, a hand-written case, or a statement in the outside suite) and either flags it or does not.
That gives four counts.

| Count | Meaning |
|---|---|
| TP | the item is vulnerable and the tool flagged it for the right weakness family |
| FN | the item is vulnerable and the tool did not |
| FP | the item is safe and the tool flagged it anyway |
| TN | the item is safe and the tool stayed quiet |

Check that anyone can do: TP + FN must equal the number of vulnerable items, FP + TN the number of safe items, and all four the total.
On the benchmark's held-out half: <!--c:current.held_out.codesentinel.tp-->221<!--/c--> + <!--c:current.held_out.codesentinel.fn-->0<!--/c--> = <!--c:current.held_out.n_vulnerable-->221<!--/c--> vulnerable files, <!--c:current.held_out.codesentinel.fp-->2<!--/c--> + <!--c:current.held_out.codesentinel.tn-->417<!--/c--> = <!--c:current.held_out.n_safe-->419<!--/c--> safe files,
<!--c:current.held_out.n_total-->640<!--/c--> in all. Code: `codesentinel/validation/benchmark.py`, function `_cell`.

## 2. The rates

| Name used in this project | Formula | Also called | Source |
|---|---|---|---|
| Catch rate (recall) | TP / (TP + FN) | sensitivity, true positive rate | Fawcett 2006 [1] |
| False-alarm rate | FP / (FP + TN) | false positive rate, 1 minus specificity | Fawcett 2006 [1] |
| Precision | TP / (TP + FP) | positive predictive value | Fawcett 2006 [1] |
| Catch rate minus false-alarm rate | TP / (TP + FN) minus FP / (FP + TN) | Youden's J; the OWASP Benchmark's score uses the same difference | Youden 1950 [2], OWASP Benchmark [3] |

Worked example, CodeSentinel on the held-out half, from `reports/validation/current.json`:

- catch rate = <!--c:current.held_out.codesentinel.tp-->221<!--/c--> / (<!--c:current.held_out.codesentinel.tp-->221<!--/c--> + <!--c:current.held_out.codesentinel.fn-->0<!--/c-->) = <!--c:current.held_out.codesentinel.recall-->1.0<!--/c-->
- false-alarm rate = <!--c:current.held_out.codesentinel.fp-->2<!--/c--> / (<!--c:current.held_out.codesentinel.fp-->2<!--/c--> + <!--c:current.held_out.codesentinel.tn-->417<!--/c-->) = <!--c:current.held_out.codesentinel.false_positive_rate-->0.0048<!--/c-->
- precision = <!--c:current.held_out.codesentinel.tp-->221<!--/c--> / (<!--c:current.held_out.codesentinel.tp-->221<!--/c--> + <!--c:current.held_out.codesentinel.fp-->2<!--/c-->) = <!--c:current.held_out.codesentinel.precision-->0.991<!--/c-->
- catch rate minus false-alarm rate = <!--c:current.held_out.codesentinel.youden-->0.9952<!--/c-->

The same four lines for Bandit: <!--c:current.held_out.bandit.tp-->94<!--/c--> / (<!--c:current.held_out.bandit.tp-->94<!--/c--> + <!--c:current.held_out.bandit.fn-->127<!--/c-->) = <!--c:current.held_out.bandit.recall-->0.4253<!--/c-->; <!--c:current.held_out.bandit.fp-->15<!--/c--> / (<!--c:current.held_out.bandit.fp-->15<!--/c--> + <!--c:current.held_out.bandit.tn-->404<!--/c-->) = <!--c:current.held_out.bandit.false_positive_rate-->0.0358<!--/c-->;
precision <!--c:current.held_out.bandit.precision-->0.8624<!--/c-->; difference <!--c:current.held_out.bandit.youden-->0.3895<!--/c-->.

Rates are stored rounded to four decimal places. A percentage shown next to a fraction, such as "k/n (x%)", is 100 times k divided by n,
rounded to one decimal place.

## 3. The interval around a rate

A rate measured on a few hundred files is an estimate. Each rate in the validation records carries a 95% Wilson score interval [4].
For k successes in n trials, with p = k/n and z = 1.959964 (the 97.5th percentile of the standard normal distribution):

```
centre     = (p + z^2 / (2n)) / (1 + z^2 / n)
half-width = z * sqrt( p(1 - p)/n + z^2 / (4 n^2) ) / (1 + z^2 / n)
interval   = centre - half-width  to  centre + half-width
```

Why this interval and not the textbook "p plus or minus z times the standard error": that one gives a zero-width interval when a tool catches
everything or flags nothing, which is exactly the case here, and its coverage is erratic even at large n. Brown, Cai and DasGupta [5]
recommend the Wilson interval for small n; Newcombe [6] compares seven methods and recommends the score methods.

Worked example: the catch rate above has the interval <!--c:current.held_out.codesentinel.recall_ci_lo-->0.9829<!--/c--> to <!--c:current.held_out.codesentinel.recall_ci_hi-->1.0<!--/c-->, and the false-alarm rate <!--c:current.held_out.codesentinel.false_positive_rate_ci_lo-->0.0013<!--/c--> to <!--c:current.held_out.codesentinel.false_positive_rate_ci_hi-->0.0172<!--/c-->.
So "caught every vulnerable file" is a statement about these files; the interval says what it supports beyond them, and only for files
like these.

Code: `codesentinel/rig/stats.py`, function `wilson`. How it is checked (`tests/test_math.py`):

1. Against the definition. The interval's two ends are the two values of P that solve (p - P)^2 = z^2 P(1 - P)/n, which is how Wilson derived it. The test finds those two values by bisection, without using the formula above, and compares.
2. Against two closed forms that follow from the equation by algebra: when k = 0 the upper end is z^2 / (n + z^2), and when k = n the lower end is n / (n + z^2).
3. On the four data sets Newcombe uses as examples in his Table I (81 of 263, 15 of 148, 0 of 20, 1 of 29). The test compares with the bisection solution, not with his printed values, which were not available to copy here.

## 4. Other statistics in the code

These are used by the multi-agent evaluation rig (`codesentinel/rig`). The capstone's published tables do not depend on them.

| Statistic | Where | What it is | Source |
|---|---|---|---|
| Exact McNemar test | `stats.mcnemar_exact` | For two methods run on the same items: of the items where they disagree, is the split further from even than chance would give? Two-sided binomial tail with probability one half. | McNemar 1947 [7] |
| Paired bootstrap | `stats.paired_bootstrap` | Resample the items with replacement, recompute the mean difference each time, take the 2.5th and 97.5th percentiles. Seed fixed and reported. | Efron 1979 [8] |
| Cohen's kappa | `dataset.kappa` | Agreement between two reviewers beyond what their own yes rates would produce by chance: (observed - expected) / (1 - expected). | Cohen 1960 [9] |

## 5. What the arithmetic does not tell you

- A rate is only as good as its labels. The benchmark's labels come from its authors; the hand-written cases' labels are an AI assistant's judgment until the owner has read them; the outside suite's labels were written to test another tool.
- The intervals treat files as independent draws. Benchmark files are generated from templates and are not independent, so the true uncertainty is wider than the interval.
- The split of the outside suite is by a hash of the file path: the first byte of SHA-256 of "outside-split-1:" followed by the path, even for development and odd for held-out. It cannot be chosen by hand, but sibling files for one rule can land in different halves.
- Two tools with the same catch rate can catch different files. That is why the tables that combine tools count files, never multiply rates.

## 6. How to check all of it yourself

```bash
python -m pytest tests/test_math.py -q      # recomputes every rate and interval in every record
python scripts/claims.py --check            # every published number equals the value in the record it cites
```

## Sources

1. T. Fawcett, "An introduction to ROC analysis", Pattern Recognition Letters 27(8), 861-874, 2006. https://doi.org/10.1016/j.patrec.2005.10.010
2. W. J. Youden, "Index for rating diagnostic tests", Cancer, 1950.
3. OWASP Benchmark project, scoring description. https://owasp.org/www-project-benchmark/
4. E. B. Wilson, "Probable inference, the law of succession, and statistical inference", Journal of the American Statistical Association 22(158), 209-212, 1927. https://doi.org/10.1080/01621459.1927.10502953
5. L. D. Brown, T. T. Cai, A. DasGupta, "Interval estimation for a binomial proportion", Statistical Science 16(2), 101-133, 2001. https://doi.org/10.1214/ss/1009213286
6. R. G. Newcombe, "Two-sided confidence intervals for the single proportion: comparison of seven methods", Statistics in Medicine 17, 857-872, 1998.
7. Q. McNemar, "Note on the sampling error of the difference between correlated proportions or percentages", Psychometrika 12(2), 153-157, 1947. https://doi.org/10.1007/BF02295996
8. B. Efron, "Bootstrap methods: another look at the jackknife", The Annals of Statistics 7(1), 1-26, 1979. https://doi.org/10.1214/aos/1176344552
9. J. Cohen, "A coefficient of agreement for nominal scales", Educational and Psychological Measurement 20(1), 37-46, 1960. https://doi.org/10.1177/001316446002000104
