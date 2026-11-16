Write docs/refactor-plan.md from docs/explore-report.md: the plan to split
src/prettytable/prettytable.py into files under 600 lines.

The plan is written for me, not for an agent. I have to read it in ten minutes and say yes
or no. No line numbers in the prose; they belong in the explore report. Under 120 lines.
Six sections, in this order:

- Result. Two or three sentences: how many files, what the module becomes, and what stays
  exactly the same for anyone importing prettytable.
- Rules. What the split may not do: no behaviour change, no edit under tests/, every name
  imported from prettytable.prettytable keeps working, every file under 600 lines.
- Files. A table, one row per new file: name, what it holds in plain words, estimated size.
- Decisions. The questions the layout forced, each with its answer in one or two sentences.
  One of them: how a method that reads self._align from a file that never declares it
  passes mypy in strict mode.
- Moves. A numbered list, one line per commit: what moves where. Each commit leaves the
  checks green.
- Checks. The checks from CLAUDE.md, after every commit. Nothing else.

Do not touch code. Do not start the split.
