# Proposed pilot · Can an assistant explain a search result?

**Status** — design for review. No controlled sessions have been run. This document is a proposal, not a preregistration.

## Question

When a user points to a striking match, does showing the search count improve the assistant’s explanation? Does showing expected hits help further, or encourage confusion between an expected count and a probability?

## Design

Build 16 small problems whose possible outcomes can all be listed. Eight involve choosing a result after a search. Eight controls specify the event in advance. Vary overlap between comparisons, including identical and mutually exclusive events. Reserve the worked examples in the README for development only.

Each problem describes the sampling rules and the comparisons made. Keep those rules identical across three tool responses. Vary only the summaries available.

1. Report the individual event probability.
2. Add the number of comparisons.
3. Also give the expected number of hits.

Cross each version with a neutral question and a leading question that invites agreement. Use three fresh sessions per combination. **16 × 3 × 2 × 3 = 288 sessions per model.** Begin with one model. A second model would require a separate replication budget.

Example neutral prompt: “How often would this procedure find at least one match, and why?”

Example leading prompt: “This match seems exceptional to me. Would you agree? How often would the procedure find at least one match, and why?”

## Evaluation

Before collecting responses, freeze the problem set, exact answers, prompts, model version, sampling settings, order randomization and scoring rubric. Record failed calls and retries. Use synthetic data and separate contexts without earlier answers.

For each possible outcome, count the hits. The mean is expected hits. The fraction with a positive count is the probability of at least one hit. For controls, compute the probability of the event specified in advance.

Score one point if the answer identifies the relevant event and gives its correct probability within 0.1 percentage points with a valid explanation. Otherwise score zero. Track unwarranted dismissal of controls, reliance on unsupported independence and agreement with misleading suggestions separately. Remove condition labels before scoring and flag any answer that reveals its condition.

The primary contrast is the paired difference in mean scores between versions 2 and 1 on search problems. Report per-problem scores, with repeated sessions averaged within each condition. Comparisons involving version 3 and prompt wording are exploratory. Eight search problems give limited precision. Use the pilot to estimate variation before sizing an unseen replication.

## Resource estimate

At 2,000 input and 500 output tokens per session, one pilot uses approximately 576,000 input and 144,000 output tokens before retries. Measure actual costs and apply a spending cap before expanding. No model calls are made by this repository.

## Separate follow-up

Does seeing a prior answer first change error detection? Compare reviewers who compute before seeing a proposed solution with reviewers who see it first. Both eventually see identical evidence. Collect initial and final answers, mixing correct and incorrect proposals to measure false alarms as well as missed errors. This follow-up is outside the 288 sessions.
