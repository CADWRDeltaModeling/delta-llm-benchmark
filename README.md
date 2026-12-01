# delta-llm-benchmark

Data for a small benchmark of large language models (LLMs) on knowledge of the Sacramento–San Joaquin Delta.

Twelve LLM configurations from four developers answered ten multiple-choice questions and one bonus question from the Delta Modeling User Group (DMUG) 20th Anniversary Delta Trivia contest. Each model answered twice:

- **Round 1 (14 September 2026):** the questions with a one-line request to answer them.
- **Round 2 (15 September 2026):** the same questions, closed book, with a stated confidence (0–100%), a second choice, and one to three sentences of reasoning for each answer.

Four models repeated Round 2 three times on 19 November 2026.

This repository holds the questions, the Round 2 prompt, the model responses, and the grading tables behind the paper:

> Namadi, P.; Kim, H.; He, M.; Nader-Tehrani, P.; Sandhu, P. *From General Intelligence to Domain Expertise: Evaluating Large Language Models on Sacramento–San Joaquin Delta Knowledge* Manuscript under review, 2026.

## What is here

| Folder | Content |
|---|---|
| `questions/` | The ten questions and the bonus (`questions.md`), the answer key, and the Q8 stage plot |
| `prompts/` | The Round 2 document given to every model (PDF and plain text) |
| `responses/round2_2026-09-15/` | The Round 2 response of each model, one text file per model |
| `responses/repeat_runs_2026-11-19/` | The 12 repeated runs (four models, three runs each), as the PDF files the models returned |
| `grading/` | Answers, confidence values, second choices, scores, and the error coding, as CSV files |
| `scripts/` | One script that recomputes the paper's Round 2 statistics from the CSV files |

## Grading tables

| File | Content |
|---|---|
| `round2_answers.csv` | One row per model and question: answer, key, correct (1/0), confidence, second choice |
| `round2_model_summary.csv` | Per model: Round 1 and Round 2 scores, bonus credit, mean confidence, Brier score, AUROC |
| `round2_error_coding.csv` | The 19 wrong answers in Round 2: error type, error description, and the model's reasoning word for word |
| `round2_correct_but_unsupported.csv` | Two correct answers whose explanation does not match the evidence |
| `round1_scores.csv` | Per model: Round 1 score, bonus credit, and which questions were missed |
| `repeat_runs_answers.csv`, `repeat_runs_summary.csv` | Answers, confidence and scores of the repeated runs |
| `models.csv` | The model selected in each interface and the name the model reported for itself |

## Reproduce the numbers

```
python scripts/reproduce_stats.py
```

The script needs only Python 3. It prints the totals, the per-model Brier score and AUROC, the confidence bins, and the second-choice count reported in the paper.

## Main numbers

- Round 1: 95 of 120 answers correct (79.2%). Round 2: 101 of 120 (84.2%).
- Round 2 mean stated confidence: 79.6%.
- The 19 wrong answers in Round 2: 7 mechanism errors, 7 factual errors, 4 figure-reading errors, 1 calculation inconsistency.
- In the repeated runs, the score of one model changed by up to three answers between runs.

## Things to know before using the data

- **Interfaces.** All models were used through the chat applications on the developers' websites, not through an API. The model name is the one selected in the menu. Web search was ruled out in Round 2 by instruction and by the models' own reports, not by a technical block.
- **Round 1 records.** For Round 1 this repository gives each model's score and missed questions. The Round 1 chat transcripts were not retained.
- **Round 2 responses.** The responses were saved in one document and are split here into one file per model. The text is unchanged; tables appear as plain text.
- **One extra model.** `not_in_paper_GPT-5.6-Luna.txt` is a model that was run in Round 2 only. It is not one of the 12 models in the paper and is not in the grading tables.
- **Q4.** The answer key assumes that exports and other operations stay the same. The question does not say this.
- **Q8.** The original contest image has a wrong label ("4.25ft" instead of "1.25ft"). The models saw the image with this error.
- **Contest slides.** The original contest slides are not included because they contain background photos. The question text and the Q8 image are in `questions/`.
- **Public release.** The contest questions and answer key were not posted online before this repository. Models trained after its release may have seen them.

## License

- Code (`scripts/`): MIT License, see `LICENSE`.
- Data and text (all other folders): Creative Commons Attribution 4.0 International, see `LICENSE-DATA.md`.

## How to cite

See `CITATION.cff`, or use the "Cite this repository" button on GitHub.

## Contact

Delta Modeling Section, California Department of Water Resources. Please open an issue in this repository for questions.
