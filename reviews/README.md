# Reviews

One file per lord: `reviews/<lord>.md`. Claude writes it, Gemini reads it.

A review lists where the playbook page and the data disagree. It does not fix anything and it does not judge strategy.

| Column | Content |
|---|---|
| Tab | Number and name of the tab |
| Page says | The words on the page |
| Data says | Exact name or number, and the data file |
| Type | Wrong, unclear or missing data |
| Changes the build? | Yes or no |

- **Unclear**: the name could mean several things. The row lists every possible match. No guess.
- **Missing data**: nothing in `data/` can confirm it. The row says where the fact must come from.

When Gemini's brief is back, `reviews/<lord>_brief.md` holds the result of its check: what passed, what is wrong and changes the build, and smaller points.
