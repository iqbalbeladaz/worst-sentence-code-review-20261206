# Candidate sentences (all ≤ 280 chars, verified)

Judged against the brief, most important first: (1) a single worst
sentence someone would hear in a code review, said as the sentence
itself; (2) funniest, with a laugh from recognition; (3) specific about
real code review work — a diff, a pull request, a variable name, a failed
test; (4) sounds like something a person would really say across a desk,
in one breath; (5) fresh, not the stock lines about not compiling, working
on my machine, or tests being somebody else's problem.

## Chosen

> Your function is 400 lines long, your variable is called `data2_final`, and somehow the scariest part is that all the tests pass. (129 chars)

Three concrete details stack into one escalation — long function, cursed
variable name, green tests — and the punch lands on the last clause: the
dread is not broken code, it is code nothing catches. A reviewer could
say it in one breath; no setup, no explanation, no stock complaint.

## Shortlist, rejected

- I stopped reading your diff at line 47, approved it anyway, and the test you deleted was the only one covering this exact bug. (133) — strong and specific, but "approved without reading" is a familiar angle, and two clauses of confession crowd the punch.
- I left 47 comments on your PR and 46 of them just say "why?" (61) — funny and human, but the joke is a gimmick (counting comments) rather than a sentence a reviewer would actually leave; thin on specifics.
- LGTM — I didn't actually read the diff, I just wanted the red badge on the PR to go away. (91) — instantly recognisable, but the "didn't read it" angle is the most common one in the field; not fresh enough.
- Your PR touches 42 files, renames the only variable I understood, and the commit message just says "fix stuff". (115) — specific, but three grievances in a list read like a complaint, not one sentence landing a punch.
- The test you deleted was the only one that caught this bug, and it caught it in production. (94) — sharp and painful, but leans on a failed test alone; less layered than the chosen line, and "caught it in production" is a well-worn closer.
- I rewrote your whole PR in my head while reviewing it, and honestly mine was better. (84) — human and cutting, but more arrogant than funny, and it names no concrete artifact beyond "PR".
