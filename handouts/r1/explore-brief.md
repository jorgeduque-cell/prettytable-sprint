Use the Explore subagent on src/prettytable/prettytable.py. Report, with line numbers:

1. The sections marked by banner comments (lines of #): name, first line, last line, number of methods.
2. For each section, the self._ attributes it reads or writes, and the private methods it calls that are defined in another section.
3. Every name that code outside this file imports from it. Check src/prettytable/__init__.py, colortable.py, __main__.py, and grep tests/ for "prettytable.prettytable".
4. The attributes __init__ assigns, with the type each one holds.
5. A file layout that keeps every file under 600 lines, with the estimated size of each file.

Return tables, not prose. Do not propose code changes. Do not read tests/test_prettytable.py in full; grep it.

The subagent only reads. When the report is back, save it as is to docs/explore-report.md.
