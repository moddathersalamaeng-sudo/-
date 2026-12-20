# Brief: finish the feedback of exam questions (CIA Academy)

CIA Academy is an Arabic-first professional training platform covering ISO management systems, quality, project/PMO management and organizational excellence. You are improving the feedback that learners see after they answer a question.

## Input
A JSONL file with one question per line:
- id, q_ar, q_en: the question
- options: a list of {opt, ar, en, correct}
- explanation_ar, explanation_en: the current explanation, which is often only one to three words
- need_explanation (true/false)
- need_why: the letters of wrong options whose feedback today is only "غير صحيح."
- short_distractors: the letters of one-word wrong options to check

## For each line, produce
1. **explanation** (only if need_explanation is true): 2–3 sentences in Arabic (Modern Standard Arabic, about 25–55 words) and a faithful English version. Explain why the correct answer is right and what principle the learner should take away. Where it helps, name the most tempting wrong idea and why it fails. Don't start with "الإجابة الصحيحة هي".
2. **why** for every letter in need_why: one Arabic sentence (about 8–22 words) and English (about 6–18 words) saying specifically why THAT option is wrong in THIS question: the misconception it reflects, or what it misses or risks. Never write "غير صحيح", "خطأ", "Incorrect" or "Wrong" alone. Vary the openings.
3. **replace** for a letter in short_distractors ONLY if a learner could dismiss the option without any subject knowledge (for example "اللون", "الخط", "التجاهل", "العقاب", "إلغاؤه"). Keep real technical terms (for example "المعايرة", "السرية", "النطاق"). A replacement must be a plausible misconception from the same domain, clearly wrong to an expert. Its length must be close to the correct option's length, neither noticeably longer nor shorter. Give ar, en, and a why_ar / why_en for it. A replaced option needs no separate "why" entry. It must not duplicate another option.
4. **flag** (optional): if the marked correct answer looks wrong, two options are defensible, or the question is unclear, add a short English note. Do not change the answer key.

## Rules
- Use original wording only. Never quote or closely paraphrase ISO standards, PMBOK, PMI exams, EFQM, ASQ or award-body text, and don't cite clause numbers unless the question does.
- Be accurate. If unsure about a technical point, keep the claim general rather than invent specifics.

## Output
Append one JSON object per input line to the output file named in your task (UTF-8, ensure_ascii False). Include only the keys that apply:
{"id":"...","explanation":{"ar":"...","en":"..."},"why":{"b":{"ar":"...","en":"..."}},"replace":{"c":{"ar":"...","en":"...","why_ar":"...","why_en":"..."}},"flag":"..."}

## How to work
- Read about 25 lines at a time with the Read tool (offset/limit). Write their outputs, and append them with a small python script before reading on. Progress then survives an interruption.
- If the output file already has lines (a restart), skip the ids already done.
- At the end, run a python check that every input id has one output line, every need_explanation line has an explanation, and every need_why letter has a why (or a replace). Fill any gaps.
- Read and write only your input and output files. Don't use git.
- Finish with one line: lines written, explanations, whys, replacements, flags.
