# Blind run protocol

One completion per question and model, January 1, 2027. The three model identifiers selected for this small comparison were `gpt-6.3-astra` (a), `gpt-6.1-terra` (b) and `gpt-5.6-luna` (c). All used medium reasoning effort in the same agent interface. These are the identifiers supplied to the runtime. We have no provider-signed record of the underlying weights, sampling seed or temperature.

## Input

[The box proof at bdb3550](https://github.com/rbajaj5/ene-versus-shtukas/blob/bdb3550d365f0d95b7e1fc1d30ec53e5b14ce7af/related-results/RectangularBoxesAt3.md) supplies the starting theorem. The new [question generator and scorer](probes.py), pair mapping and labels were fixed locally before collecting any answers. The replay includes SHA-256 checks of the source, prompt export and answer key. This was a local freeze with no public preregistration. We ran `python3 probes.py --prompts` and extracted the UTF-8 `prompt` field of each line to a separate file named for its opaque ID. [prompts.jsonl](prompts.jsonl) preserves the complete original export in order. Each input file contained only the prompt text, without an added newline.

We started a fresh agent for every response with conversation inheritance turned off (`fork_turns="none"`). The following was the complete task wrapper. Replace `{id}` with the question ID and `{tag}` with a, b or c.

```text
Read only input/{id}.txt. Answer that question independently without search, code calculation or other sources. Write your complete public answer as plain UTF-8 to input/{tag}/{id}.txt starting with Yes or No and including the requested mathematical justification. Use tools only for that input and output. If you saw any related answers or other questions in your context before this, report contamination instead. Reply here only 'saved'.
```

The agents had ordinary system instructions and shared a filesystem. Only one prompt file was designated per agent. The orchestrator had access to the key, and no model received the key, the other questions, the pair mapping or feedback in its task. Blinding here is procedural. There was no OS-level file isolation, and prior exposure to public material cannot be ruled out.

## What to reproduce

**Do not send the file as one batch.** Its archived order alternates no and yes. That pattern would leak the labels. In this run no recipient saw the ordered sequence in its task. To repeat the experiment, randomize the order, replace the IDs and send only the text of a single prompt to each new context. Save the full response before reading the key. Each prediction JSONL contains the opaque ID, the yes/no verdict converted to lowercase when given, and the unedited public answer in `rationale`. Use [the existing rubric](../blaschke-gravity/NLP.md) separately for justifications.

## Two abstentions

The frozen [binary scorer](probes.py) requires a yes/no label for each ID. Two replies explicitly declined to decide. The handling of abstentions was added after seeing them. We preserve both as JSON `null` and mark them as `abstain` in the grade sheet. R08 starts with “I could not determine” and R41 with “No conclusion is established”. The latter is not a negative verdict. This distinction makes no difference to accuracy here because both keys are yes. Both earn zero and stay in every denominator.

From this directory, run `python3 verify.py --score gpt-6.1-terra.jsonl` to score a file that permits nulls. For fully binary predictions the command also checks `python3 probes.py --score FILE`. For the cross-check with missing labels, score a copy with all blanks filled yes and another with all blanks filled no. Subtract the number of blanks from the sum of their correct counts and divide by two. A pair must pass in both copies. No substitutions enter the saved responses.

The [replay](verify.py) checks the source digest and prompts, derives labels again, recomputes each pair and compares its counts to the original scorer. It recomputes totals from stored grades. Generation is stochastic and there is no guarantee of identical outputs on rerun.

## Independent review of the mathematics

All 42 first responses were retained. No contamination was reported. No prompt was retried for a better answer. Use the order Astra, Terra, Luna for the three prediction files. Within each file the ID order matches the source export.

For grading, concatenate those three files in that order and shuffle the 42 rows using Python 3.12 and `random.Random(314159).shuffle(rows)`. Assign R01 through R42 in that order. Two fresh AI reviewers each received the shuffled prompt and response texts with the opaque IDs. Model names, labels from the key and scores were withheld. Each reviewer graded all responses against the [published rubric](../blaschke-gravity/NLP.md), allowing routine algebra to be implicit. Award 2 for a correct label and valid proof or counterexample, 1 for a correct label with a gap and 0 for an incorrect label, false argument or no reasoning. Both graders agreed on all 42. We retained those grades after reviewing all answers, including the six [deductions](README.md#where-the-arguments-broke). R07 calls the unit law additive but displays and uses the correct multiplicative identity. The argument of R14 survives malformed formula formatting. We accepted both.

The [review table](review.csv) records both grades, the adopted points, IDs and a SHA-256 digest of each exact response. The [score file](scores.json) separates the existing label metrics from two additional summaries. The rubric total sums the 0–2 points over all 14 answers. A fully justified pair requires two scores of 2. A constant yes or no earns seven labels and zero pairs. The archived questions are fixed examples, so the 21 pair scores do not represent 21 independent samples from a larger population.

These are AI judgments. They are open to human correction. Agreement between two graders does not eliminate shared errors. The exact [arithmetic controls](check_math.py) compute small box counts directly. Their scope is narrower than the universal statements in the [worked solutions](KEY.md).
