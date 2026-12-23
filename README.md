# MU Research

**How should an AI assistant explain a coincidence it found after searching hundreds of possibilities?**

Independent research on statistical reasoning, tool use and reproducibility. This repository contains two worked examples and a proposed evaluation of AI assistants. The examples run offline without an account, API key or private MU Core code.

[Study protocol](PROTOCOL.md) · [Eclipse methods and sources](ECLIPSES.md) · [Python checks](reproduce.py) · [Data](eclipses.csv)

## Try it in a minute

Download the repository, open its directory and run Python 3.9 or later with assertions enabled.

```sh
python3 reproduce.py
```

The script uses only the standard library. It enumerates the probability examples, checks the catalogue IDs, converts eclipse times to dates and tests the counts below. A failed check raises an assertion error.

## The same expected count can hide different odds

Imagine a wheel with 260 numbered positions. One position is selected uniformly and stays fixed. You make your guesses before seeing it. Each correct guess counts as a hit, even if repeated.

| Strategy | Expected hits | Chance of at least one hit |
|---|---:|---:|
| Guess once | 1/260 | 0.38% |
| Repeat one guess 258 times | 258/260 | 0.38% |
| Guess 258 distinct positions | 258/260 | 99.23% |

Each guess has the same chance of success. Repeating the same guess gives you 258 hits or none. With distinct guesses, at most one can succeed. To explain the difference, an assistant needs to know how the comparisons overlap.

A second example assigns three labels to each position. The first is its remainder modulo 13. The other two are functions of that remainder. Matching all three labels has probability **1/13** because matching the first guarantees the others. Counting each label as independent would exaggerate the evidence.

## What happened when we compared two calculations?

In an exploratory exchange, Claude and ChatGPT helped investigate eclipses on a repeating 260-day count. Two calculations disagreed on whether eclipses occupied 124 or 125 positions. The discrepancy led to a question about how to assign a date to an eclipse near midnight.

Using the UT date of greatest eclipse across 1900–2099, the script finds **909 eclipses on 124 positions**. No pair of occupied positions is separated by 130 steps. The [case study](ECLIPSES.md) explains why the time convention matters and counts unsuccessful predictions alongside successful returns.

These exchanges helped generate hypotheses. The models could share prior knowledge, and results passed between them. The evidence here comes from the explicit computations. The [proposed 288-session pilot](PROTOCOL.md) would evaluate model behaviour under controlled conditions. No pilot outcomes are claimed.

## Scope

The wheel is a mathematical indexing convention. The examples make no claims about personal meaning, cultural intent or causal effects. Please report discrepancies with the input row, convention, Python version and observed result.
