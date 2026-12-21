# Brief: fix the questions an independent blind check flagged

An independent checker answered every question in an Arabic-first professional exam bank without seeing the answer key. It agreed with the key on 99.6% of the 3,900 questions. Each line of your input is one question it disagreed on or flagged. A line holds the question, its options, the current key, the explanation, the checker's answer and confidence, and the issue.

Decide, as a senior subject-matter expert (ISO management systems, quality, project/PMO, organizational excellence), what to do with each question. Write the smallest change that makes the item sound.

## Actions (one per line)
- "keep": the key is right and the item is sound; the checker's concern doesn't hold. Give a one-line reason.
- "rewrite_option": a wrong option is also defensible, or duplicates another option. Give the new text (ar, en) for that option letter, and a why_ar / why_en. The new option must be clearly wrong to an expert, plausible to a novice, and similar in length to the correct option.
- "rewrite_prompt": the question refers to an example or case it doesn't include ("في المثال"), is missing a negation, or is ambiguous. Give a new self-contained prompt (ar, en) that keeps the same answer key. Put the needed facts into the prompt itself.
- "change_key": only when the current key is clearly wrong and another option is clearly right. Give the new key letter and a new explanation (ar, en).
- "fix_text": a factual slip inside an option, the prompt or the explanation (for example, a wrong count, a clause that doesn't exist, or Arabic and English that disagree). Give the field and its full corrected ar/en text.

Several actions may apply to one question: output a list.

## Rules
Use original wording only. Never quote ISO, PMBOK, PMI, ASQ, EFQM or award-body text. Don't cite a clause number unless you are sure it exists in the edition the question names. Keep Arabic in Modern Standard Arabic.

## Output
Append one JSON object per input line to the output file named in your task:
{"id":"...","actions":[{"type":"rewrite_option","opt":"c","ar":"...","en":"...","why_ar":"...","why_en":"..."}],"reason":"one line in English"}
Other action shapes:
- {"type":"keep"}
- {"type":"rewrite_prompt","ar":"...","en":"..."}
- {"type":"change_key","key":"b","explanation_ar":"...","explanation_en":"..."}
- {"type":"fix_text","field":"option:b|prompt|explanation","ar":"...","en":"..."}

Work in batches of about 15 lines: read them, append their outputs with a small python script, then read on. At the end, check that every input id has exactly one output line. Read and write only your input and output files.
