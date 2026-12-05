# 03. Statistics in One Picture

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/vinit-dev-repo/ai-in-one-picture/blob/main/03-statistics.ipynb)

Notebook: [`03-statistics.ipynb`](../03-statistics.ipynb)

## What this sheet is

Probability and statistics in full: describing data, the rules of probability, counting, Bayes, random variables, the named distributions, joint distributions and correlation, sampling distributions and the central limit theorem, estimation, confidence intervals, hypothesis tests, A/B tests and ANOVA, regression inference, chi-square tests, and information measures.

- **Story world:** Mithai Ghar, Kiran's sweet shop, where 500-gram boxes are packed and every question is about whether a number can be trusted.
- **Before you start:** Sheets 01 and 02.
- **Size:** 17 sections, 17 runnable code cells, 14 diagrams, 12 named mistakes, 13 self-check questions.
- **Good to know:** Every hand result is repeated in code and checked with an assert. Simulations show what a confidence level, a false-alarm rate and peeking at an A/B test really mean.

## How it teaches

Ideas in this sheet follow the same steps, in this order. A small idea may skip a step; none changes the order.

| Step | What you see | Why it is there |
|---|---|---|
| **A request** | Kiran asks for something, in a yellow strip | the next idea appears only when the story needs it |
| **In plain words** | the idea with no jargon, usually with an everyday comparison | you can explain it to someone else before seeing any symbol |
| **By hand** | the same idea with numbers small enough for mental arithmetic | the formula that follows is a summary of something you already did |
| **The formula** | the arithmetic rewritten in symbols, every symbol named | notation stops being a barrier |
| **Why this, and the alternatives** | one other method tried or compared, and when it would be better | you learn to choose, not only to apply |
| **The plan, in plain words** | numbered steps before each code cell | you know what the code will do before reading it |
| **Code** | the long way first, then the library shortcut, with a check that they agree | the shortcut is never magic |
| **A diagram or plot** | drawn to answer one stated question | pictures carry structure that prose cannot |
| **A named mistake** | the trap, a memorable name, and the cure | mistakes with names are easier to spot in your own work |
| **Check yourself** | a question with the answer folded away | you find out whether it stuck before moving on |

### What is worked by hand here

Seven box weights summarised, a tray of 20 sweets, two cooks and an underweight box, a four-row complaint table, a carton of ten, a 2x2 joint table, six intervals, three tests, a paired comparison of six shops, a five-point regression, and two chi-square tables.

## The path through the sheet

Each section opens with a request from Kiran. The request is the reason the idea is needed.

| # | Kiran asks | Idea it leads to |
|---|---|---|
| 1 | "Describe this morning's boxes in two numbers." | Centre, spread, box plots |
| 2 | "What is the chance a piece has silver leaf?" | Sample space, events, rules of probability |
| 3 | "How many different gift boxes can I offer?" | Product rule, permutations, combinations |
| 4 | "A box is underweight. Which cook made it?" | Conditional probability, Bayes, independence |
| 5 | "How many complaint calls should I expect?" | Random variables, pmf, cdf, expectation, variance |
| 6 | "How many bad boxes in a carton of ten?" | Bernoulli, binomial, geometric, negative binomial, Poisson |
| 7 | "How often is a box under 494 grams?" | Density, normal, standardising, exponential |
| 8 | "Do big orders pay by card?" | Joint, marginal, conditional, covariance, correlation |
| 9 | "I weighed 16 boxes. How far off can the average be?" | Sampling distributions, standard error, central limit theorem |
| 10 | "Give me your best single guess." | Estimators, bias, method of moments, maximum likelihood, MAP |
| 11 | "Now give me a range I can trust." | Confidence intervals: z, t, proportion, variance, bootstrap |
| 12 | "Is the machine really set to 500?" | Hypotheses, errors, power, p-values, one-sample tests |
| 13 | "Did the new display sell more?" | Paired and two-sample tests, A/B tests, ANOVA, many tests |
| 14 | "Do leaflets bring sales?" | Simple linear regression and its inference |
| 15 | "Do young and old customers choose differently?" | Chi-square tests |
| 16 | "How surprising is this, in one number?" | Entropy, KL divergence, mutual information |

## Sections

1. Describing data: centre and spread
2. Probability: putting a number on chance
3. Counting without listing
4. Conditional probability and Bayes
5. Random variables: turning outcomes into numbers
6. Discrete families: counting successes
7. Continuous families: the normal and the exponential
8. Two variables at once
9. From sample to population: sampling distributions
10. Point estimation: the best single guess
11. Confidence intervals: a range you can trust
12. Hypothesis testing: is it real or is it luck?
13. Comparing groups
14. Simple linear regression
15. Chi-square tests: counts in categories
16. Measuring information
17. Quick reference

## Plans before code

Each code cell is preceded by its steps in everyday language. The plans in this sheet:

- Summarise seven boxes
- Check the tray by counting and by simulation
- Count three ways
- Find the cook
- Mean, variance and the staircase
- Four families, checked against the hand numbers
- Areas under two curves
- One table, every summary
- Watch a sampling distribution form
- Test the recipes
- Build six intervals and test the meaning of "95%"
- Run three tests and measure power
- Three comparisons and one warning
- Fit, then ask how sure
- Observed against expected
- Three information measures

## Diagrams

The diagrams are embedded in the notebook and also stored as SVG files in [`assets/03-statistics/`](../assets/03-statistics/).

| File | Shows | Take-away |
|---|---|---|
| `01-boxplot.svg` | Anatomy of a box plot | The box holds the middle half of the data. A value more than 1.5 fourth spreads beyond the box is shown on its own. |
| `02-venn.svg` | Venn diagram of the tray | Every probability on the tray is a count of pieces in a region, divided by 20. Add the regions up and you get all 20. |
| `03-given.svg` | Conditional probability on a Venn diagram | P(leaf | kaju) is the overlap as a share of the kaju circle. Everything outside that circle has stopped mattering. |
| `04-cooks.svg` | Bayes rule as areas of a square | Bayes' rule compares areas: each cook's share of the boxes times that cook's underweight rate. |
| `05-apart.svg` | Disjoint events compared with independent events | Independent events must overlap (unless one is impossible). Events that cannot overlap are the opposite of independent. |
| `06-families.svg` | Discrete distribution families | Ask what is fixed and what is left to chance. The answer names the family. |
| `07-zruler.svg` | The 68-95-99.7 rule on a z ruler | Standardising relabels the axis in standard deviations. After that, every normal distribution is this same picture. |
| `08-sampling.svg` | Population, sample, statistic, sampling distribution | The sampling distribution is how much your statistic would wobble if the study were repeated. Its spread is the standard error. |
| `09-darts.svg` | Bias and variance as shots at a target | The centre is the true value and each dot is the estimate from one sample. Mean squared error adds the scatter to the squared miss of the centre. |
| `10-coverage.svg` | What a confidence level means | The 95% belongs to the recipe: across many studies, 95% of the intervals it produces cover the true value. |
| `11-tails.svg` | Rejection region and p-value on the standard normal curve | The rejection region is drawn before the data arrives. The p-value is the tail area measured from where your statistic actually landed. |
| `12-errors.svg` | Type I and type II errors | A type I error is a false alarm and a type II error is a missed effect. For a fixed sample size, lowering one raises the other. |
| `13-whichtest.svg` | A chooser for common tests | Settle two things first: the kind of number (a mean, a proportion, counts) and whether the groups are paired or separate. |
| `14-regression.svg` | Regression: explained and leftover variation | The line is chosen to make the orange sticks, squared and added, as small as possible. R-squared is the share of the variation it accounts for. |

## Named mistakes

Each is introduced where it bites, and all are collected with their cures in the sheet's quick-reference section.

- The Mean Machine
- The Double Count
- The Flipped Condition
- The Wrong Family
- The Height Trap
- Zero Means Nothing
- The Spread Swap
- The Confidence Con
- The p-Value Promise
- The Peek
- The Long Reach
- The Thin Cell

## How to study it

1. Read the request and the plain-words explanation. Stop and say it back in your own words.
2. Do the hand calculation on paper before reading the worked version.
3. Read the plan, then predict what the code cell will print. Run it and compare.
4. Change one number in the cell and predict the effect before running it again.
5. Answer "Check yourself" without scrolling up. Open the answer only after committing to one.
6. At the end, cover the right-hand column of the named-mistakes table and recall each cure.

## Running it

- **Colab:** use the badge above. Nothing to install.
- **Locally:** `pip install -r requirements.txt`, then open the notebook in Jupyter or VS Code and run all cells from the top.
