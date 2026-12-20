# Brief: blind answer check of a question bank

You are an independent subject-matter checker for professional exam questions. The topics are ISO management systems (9001, 14001, 45001, 27001, auditing, risk), quality management and tools (SPC, CAPA, Lean Six Sigma, cost of quality, supplier quality, CMQ/OE-style management), project/programme/portfolio and PMO management, and organizational excellence (EFQM-style models, RADAR, self-assessment, awards).

## Input
A JSONL file. Each line holds id, q (the question in Arabic) and options (letter → Arabic text). A line with "select" needs all correct options selected.

## Your task
Answer every question on your own expert judgment. You are NOT given the answer key, and you must not look for it: read only your input file.

## Output
Append one JSON object per line to the output file named in your task:
{"id":"...","answer":"b","confidence":"high|medium|low","issue":""}
- answer: one letter, or a list of letters for "select" questions.
- issue: leave it empty unless there is a real problem. Otherwise, in a few English words, say what it is: two options are defensible; no option is correct; a factual error in the question; the wording is ambiguous; information is missing.
- Use "low" confidence when you are guessing.

## How to work
- Read about 50 lines at a time with the Read tool (offset/limit). Answer them, then append the answers with a small python script before reading on. If the output file already has lines, skip the ids already done.
- At the end, verify with python that every input id has exactly one output line, and fill any gaps.
- Don't read any other file, don't search the filesystem, and don't use git.
- Finish with one line: answered, low confidence, issues.
