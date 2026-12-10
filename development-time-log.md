# Development Time Log

A record of focused engineering work in this repository.

Rules:

- Log only actual focused work time. Breaks, setup troubleshooting unrelated to the objective, and passive reading count only if they were the objective.
- Log a session the same day it happens. No reconstructed or estimated historical hours.
- Record failures and bugs honestly. They are evidence of debugging ability, not something to hide.
- Note where AI assistance was used and what I did without it.

## Summary

| Capability area | Sessions | Total hours |
|---|---|---|
| Software Engineering Foundations / Git, Python | 3 | 3.75 |

## Sessions

### Session 1

- **Date:** 2026-12-06
- **Duration:** 1:00
- **Capability area:** Software Engineering Foundations / Git, Python
- **Exercise/project:** Environment setup; Lesson 1 start
- **Objective:** Clone the repo locally and run a first Python program.
- **Work completed:** Installed Git, configured it, cloned the repo in VS Code; started Lesson 1.
- **Concepts practiced:** terminal basics, git clone, git status, strings, variables.
- **Tests/evaluation completed:** None.
- **Bugs/failure modes discovered:** None recorded.
- **Lessons learned:** [in your words]
- **Engineering/product tradeoffs:** N/A
- **AI assistance used:** Claude gave setup steps and explained concepts.

### Session 2

- **Date:** 2026-12-07
- **Duration:** 1:00
- **Capability area:** Software Engineering Foundations / Python
- **Exercise/project:** Lessons 1–2 (exercise1.py, exercise2.py, lesson2.py, exercise3.py)
- **Objective:** Make decisions with if/else and package logic in functions.
- **Work completed:** Wrote keyword checks with if/else and `or`; moved them into functions; upgraded Python 3.9.6 → 3.14.10.
- **Concepts practiced:** .lower(), `in`, if/else, `or`, functions, return vs print, cd/pwd/ls.
- **Tests/evaluation completed:** Manual checks with print.
- **Bugs/failure modes discovered:** File-not-found from a filename typo; wrong cd path; misleading function/parameter names.
- **Lessons learned:** [in your words]
- **Engineering/product tradeoffs:** N/A
- **AI assistance used:** Claude explained concepts and reviewed code. I wrote exercise2 without peeking; peeked on exercise3.

### Session 3

- **Date:** 2026-12-09
- **Duration:** 1:00
- **Capability area:** Software Engineering Foundations / Python
- **Exercise/project:** Lesson 3: lists and loops (lesson3.py, lesson3b.py, exercise4.py)
- **Objective:** Check many keywords with a list and a for loop inside a function.
- **Work completed:** Wrote a keyword-based `category` function using a list and a loop.
- **Concepts practiced:** lists, indexing from 0, len, for loops, return inside a loop, short-circuiting, debugging with print.
- **Tests/evaluation completed:** Manual checks with print on 4 subjects. No automated tests yet.
- **Bugs/failure modes discovered:** NameError from a mismatched list name; IndexError (off-by-one); return placed inside the loop so only the first keyword was checked (silent wrong output).
- **Lessons learned:** [in your words]
- **Engineering/product tradeoffs:** [in your words, e.g. list order affects how many checks run]
- **AI assistance used:** Claude explained concepts and reviewed my code. I wrote exercise4.py myself and peeked at earlier files while debugging.

---

## Session Template

Copy this block for each new session, numbered in order.

```markdown
### Session N

- **Date:** YYYY-MM-DD
- **Duration:** h:mm (focused time only)
- **Capability area:** e.g. Software Engineering Foundations / Python
- **Exercise/project:**
- **Objective:**
- **Work completed:**
- **Concepts practiced:**
- **Tests/evaluation completed:**
- **Bugs/failure modes discovered:**
- **Lessons learned:**
- **Engineering/product tradeoffs:**
- **AI assistance used:** What AI helped with, and what I did independently.
```
