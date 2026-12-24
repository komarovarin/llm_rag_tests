# LLM RAG Tests

Automated tests for a local LLM: [granite4.2:8b](https://ollama.com/library/granite4.2) running in [Ollama](https://ollama.com). The project checks whether the model's answers are correct and whether a second LLM call (an LLM judge) can be trusted to grade them.

## How it works

```
llm_rag_tests/
├── llm_test.py        # ask(question): one chat call, no history, thinking off
├── judge.py           # judge_for_llm(question, reference, answer) → (PASS/FAIL/UNKNOWN, reason)
├── judge_cases.py     # 10 hand-labelled answers for checking the judge
└── test/test_llm.py   # pytest tests
```

- Keyword tests check that the answer contains an expected word (`volga`) or a refusal phrase for a company that does not exist.
- A leak test checks that the answer contains no `</think>` tag.
- Judge tests send a live answer and a reference to the same model and expect `PASS`.

## Usage

Requires Ollama running locally.

```bash
ollama pull granite4.2:8b
python3 -m pip install ollama pytest
python3 -m pytest -v                  # all tests, several minutes
python3 -m pytest -v -k test_answer   # judge tests only
python3 judge.py                      # check the judge on judge_cases.py
```

## Results

> A snapshot from a few runs, not a reliable estimate. Answers change from run to run.

**The model**
- In about 3 of 10 answers, reasoning text and a `</think>` tag leak into the answer although thinking is off. The answer is then repeated.
- The main fact is usually right, the details are not: the Volga length is sometimes given as 3,240 km instead of 3,530 km, and one answer said it flows into Lake Baikal. A keyword test passes such answers.
- For a company that does not exist, the model refused to name a founder in every run.
- The first call takes about 27 s, 20 s of it loading the model.

**The judge** (same model, graded against 10 hand-labelled cases)

| Prompt | Correct verdicts |
|---|---|
| Verdict first, no rules | 7 of 10 |
| Verdict first, with rules | 9 of 10 |
| Reason first, verdict on the last line | 10, 8, 6 (4 errors were unreadable format) |
| Stricter format, 2% tolerance, exact years and counts | 29 of 30 |

- Asking for the reason before the verdict mattered most: with the verdict first, the judge once named an error and still answered `PASS`.
- The judge is reliable when it compares the answer with the reference and unreliable outside it. It missed "flows into Lake Baikal" in 3 of 8 runs, and it rejected a correct "Volga" when the reference held only the length.
- Its explanations contain wrong arithmetic and wrong facts even when the verdict is right.
- In the live judge test (4 questions × 3 runs), 11 of 12 passed. The failure was a real model error, 3,240 km, which the keyword test missed.

## Roadmap

- [x] Call the model from Python
- [x] Keyword and leak tests
- [x] LLM judge and its evaluation
- [ ] Mini-RAG on invented documents
- [ ] Retrieval tests
- [ ] Grounding and hallucination tests
- [ ] Robustness: the same question in other words
