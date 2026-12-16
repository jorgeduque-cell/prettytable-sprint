<p align="center">
  <img src="docs/img/banner.svg" alt="prettytable sprint: beautiful tables in Python" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python 3.10+">
  <img src="https://img.shields.io/badge/tests-430%20passing-2ea44f" alt="430 tests passing">
  <img src="https://img.shields.io/badge/license-BSD--3--Clause-blue" alt="BSD-3-Clause license">
</p>

# prettytable, sprint fork

**Your data in tables worth looking at**: as text, HTML, LaTeX, MediaWiki, CSV or JSON.

This is a practice fork of [prettytable](https://github.com/prettytable/prettytable), built during
an *AI for Coding* sprint: a person directs and [Claude Code](https://claude.com/claude-code)
executes, with specs, tests and hooks that keep the agent honest.
It is not the official distribution; for production use `pip install prettytable`.

## ✨ What's new

| Change | What it does | Issue |
|---|---|---|
| `header_align` | Aligns headers independently from the body | [#102](https://github.com/prettytable/prettytable/issues/102) |
| `header_vertical_char` and `TableStyle.DOKUWIKI` | A separate header separator and a DokuWiki style | [#145](https://github.com/prettytable/prettytable/issues/145) |
| `first_col_is_header` | Renders the first column as a row header in HTML | [#38](https://github.com/prettytable/prettytable/issues/38) |
| `divider_above` | Draws a divider above a row | [#265](https://github.com/prettytable/prettytable/issues/265) |
| `from_html` fix | Rows with missing cells are padded correctly | [#474](https://github.com/prettytable/prettytable/issues/474) |

The single module of about 3,350 lines was also split into files of fewer than 600 lines,
without breaking the names people already import.

## 🚀 Try it

```bash
git clone https://github.com/jorgeduque-cell/prettytable-sprint.git
cd prettytable-sprint
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\Activate.ps1
pip install -e ".[tests]"
```

```python
from prettytable import PrettyTable

table = PrettyTable(["City", "Population"], header_align="l")
table.align = "r"
table.add_row(["Adelaide", 1158259])
table.add_row(["Brisbane", 1857594])
table.add_row(["Darwin", 120900], divider_above=True)
print(table)
```

```
+----------+------------+
| City     | Population |
+----------+------------+
| Adelaide |    1158259 |
| Brisbane |    1857594 |
+----------+------------+
|   Darwin |     120900 |
+----------+------------+
```

## 🛠️ Development

```bash
pip install mypy ruff
pytest tests
mypy src
ruff check --no-fix src tests
```

## 📚 Documentation

- [PRETTYTABLE.md](PRETTYTABLE.md): the full library guide.
- [docs/](docs): plans for the refactor and the issues.
- [pulls/](pulls): a summary of each change.

## 🙌 Credits and license

prettytable was created by Luke Maurits and is maintained today by Hugo van Kemenade and its
community. This fork keeps the [BSD-3-Clause](LICENSE) license.
