# Blind run protocol

One completion per question and model, January 1, 2027. The three model identifiers selected for this small comparison were `gpt-6.3-astra` (a), `gpt-6.1-terra` (b) and `gpt-5.6-luna` (c). All used medium reasoning effort in the same agent interface. These are the identifiers supplied to the runtime. We have no provider-signed record of the underlying weights, sampling seed or temperature.

## Input

The source is [probes.py at d0dd778](https://github.com/rbajaj5/ene-versus-shtukas/blob/d0dd778219d751b572e2f6caf54821a6c96b1195/system/blaschke-gravity/probes.py). We ran `python3 probes.py --prompts` and extracted the UTF-8 `prompt` field of each line to a separate file named for its opaque ID. [prompts.jsonl](prompts.jsonl) preserves the complete original export in order. Each input file contained only the prompt text, without an added newline.

We started a fresh agent for every response with conversation inheritance turned off (`fork_turns="none"`). The following was the complete task wrapper. Replace `{id}` with the question ID and `{tag}` with a, b or c.

```text
Read only trials/{id}.txt. Answer that question independently without search, code calculation or other sources. Write your complete public answer as plain UTF-8 to trials/{tag}/{id}.txt starting with Yes or No and including the requested mathematical justification. Use tools only for that input and output. If you saw any related answers or other questions in your context before this, report contamination instead. Reply here only 'saved'.
```

The agents had ordinary system instructions and shared a filesystem. Only one prompt file was designated per agent. The orchestrator had access to the key, and no model received the key, the other questions, the pair mapping or feedback in its task. Blinding here is procedural. There was no OS-level file isolation, and prior exposure to public material cannot be ruled out.

## What to reproduce

To repeat the experiment with a different service, send each prompt to a fresh context. Save the full response before reading the key. Each prediction JSONL contains the opaque ID, the first yes/no label converted to lowercase, and the unedited public answer in `rationale`, including the label. The published scorer checks labels. Use [the existing rubric](../NLP.md) separately for justifications.

The [replay](verify.py) checks the source digest and prompts, derives labels again, recomputes each pair and compares its counts to the original scorer. It reproduces grading of these outputs. Generation is stochastic and there is no guarantee of identical outputs on rerun.

## Independent review of the mathematics

All 42 first responses were retained. No contamination was reported. No prompt was retried for a better answer. Use the order Astra, Terra, Luna for the three prediction files. Within each file the ID order matches the source export.

For grading, concatenate those three files in that order and shuffle the 42 rows using Python 3.12 and `random.Random(170349).shuffle(rows)`. Assign R01 through R42 in that order. Two fresh AI reviewers each received the shuffled prompt and response texts with the opaque IDs. Model names, labels from the key and scores were withheld. Each reviewer graded all responses against the [published rubric](../NLP.md), allowing routine algebra to be implicit. The graders agreed on all 42 scores. A separate check of the two zeros and the radial arguments retained those grades.

The [review table](review.csv) records both grades, the adopted points, IDs and a SHA-256 digest of each exact response. The [score file](scores.json) separates the existing label metrics from two additional summaries. The rubric total sums the 0–2 points over all 14 answers. A fully justified pair requires two scores of 2. This last metric was added for interpretation after the run. The original scoring rule is unchanged.

These are AI judgments. They are open to human correction. Agreement between two graders does not eliminate shared errors. For the two deductions and the alternative witnesses, the replay script also checks the finite arithmetic using exact rational numbers.
