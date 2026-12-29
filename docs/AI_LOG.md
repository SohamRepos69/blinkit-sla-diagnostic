# AI use log

I used Claude as a tutor. It wrote most of the code with blanks for me to fill in, and drafted most of the README, memo and dashboard text. I ran every script on my own computer.

| Tool | Task | Prompt summary | What it got wrong | What I changed or did |
|---|---|---|---|---|
| Claude | make_data.py | Fix the indentation lost when copying from the PDF | Nothing found | Ran it, got 20,702 rows |
| Claude | A1, A2 | Guide me through cleaning and compliance | Nothing found | Filled in blanks, ran the code |
| Claude | A3 | Guide me through three SQL queries | Nothing found | Filled in blanks, SQL and pandas agreed |
| Claude | A4 | Suggest stakeholder levels and draft the grid | Nothing found | Accepted the suggested levels |
| Claude | B1 to B5 | Guide me through the SQL and pandas analysis | Nothing found | Filled in blanks, ran the code |
| Claude | C1 to C3 | Draft the dashboard specification | Nothing found | None |
| Claude | D1 | Draft the first-read prompt | Nothing found | None |
| Claude | D2 | Give me error types to match, then write the proof code | Nothing found | Matched all 8 errors myself |
| Claude | D3 | Turn the cleaning code into functions | Nothing found | Filled in blanks, ran it |
| Claude | E1, E2 | Turn my spoken answers into the memo and explainer | Nothing found | Chose the actions from ideas Claude suggested |
| Claude | E3 | Write the distance query and draft the conclusion | Nothing found | Chose the distance option, ran the query |
| Claude | Final check | Repair Markdown formatting that Notepad broke and test the run order | Nothing found | Replaced the files and checked the page on GitHub |

## Validation note

**Sources:** the project brief and the data made by make_data.py.

**AI Usage:** Claude only, listed in the table above.

**Manual Checks:** I ran clean.py, analysis.py and pipeline.py, and checked the row counts against the brief. SQL and pandas gave the same overall and city figures. I matched all 8 errors in the D2 draft myself.

**Changes Made:** my idea to open a new store became a study, because the data does not prove it would help.

**Analysis Limits:** four weeks of synthetic data, with no rider, weather or staffing columns, so every cause is a hypothesis.
