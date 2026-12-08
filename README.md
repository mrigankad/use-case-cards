<p align="center"><img src="assets/logo.png" width="88" alt="use-case-cards logo"></p>
<h1 align="center">use-case-cards</h1>
<p align="center">Turns delivered client projects into NDA-safe use-case cards: industry, problem, what was built, measured outcome.</p>
<p align="center"><a href="https://github.com/mrigankad/use-case-cards/releases"><img src="https://img.shields.io/github/v/release/mrigankad/use-case-cards?color=111111&label=release" alt="release"></a> <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-111111" alt="MIT"></a> <img src="https://img.shields.io/badge/python-3.8%2B-111111?logo=python&logoColor=white" alt="python"> <img src="https://img.shields.io/badge/Claude%20Code-skill-111111?logo=anthropic&logoColor=white" alt="Claude Code skill"></p>
<p align="center"><img src="assets/hero.png" alt="use-case-cards"></p>
## What it does
Turns a list of delivered client projects into NDA-safe use-case cards: industry, problem, what was built, a measured outcome and the stack, with client names replaced by descriptors such as "a top-5 auto maker". Builds the card library as a grid in Paper and runs a checker on the card list for leaked client names, missing or vague outcomes and duplicate titles. Use when someone says "use-case cards", "case study cards", "client work library", "anonymised case studies", "NDA-safe case studies", or hands over a list of delivered projects to show publicly.

## How it works
1. **Read the source list.** Note each project's industry, problem, build, result and stack. Mark which results have a number in the source and which do not.
2. **Build the deny-list.** Collect every name that must not appear: client legal names, short names, parent companies, subsidiaries, codenames, internal system names, and any site or city that would identify the client. Save it as `deny-list.txt`, one term per line, using `references/descriptor-guide.md` as the guide.
3. **Write each descriptor.** Replace the client with "a top-5 auto maker", "a regional private bank", "a state power utility" and so on. Keep the size and the sector, drop the identity.
4. **Write the card fields** following `references/card-template.md`. Keep the problem and the build to one or two sentences each. Write the problem before the build, so the build answers a stated need. Leave the outcome until last, once the numbers are confirmed against the source.
5. **Write the outcome.** Use the pattern "metric, from baseline to result, over period". Keep it in the card only if the number is in the source. Otherwise move the project to the hold list with a note.
6. **Save the card list** as `cards.csv` or `cards.json` and run the checker: `python scripts/check_cards.py cards.csv --deny deny-list.txt`. Fix every FAIL. Decide each WARN and note the reason.
7. **Build the Paper grid.** Create one artboard per industry group, or one board for the full set, with cards of equal size in a three-column grid. Use `references/layout-and-paper.md` for sizes and type.
8. **Screenshot each board** with `get_screenshot` and check for clipped text, unequal card heights and any name that slipped into a layer name.
9. **Check and fix pass.** Re-run the checker on the final card list, search the Paper file's layer names and text for every deny-list term, then `export` and call `finish_working_on_nodes`. Repeat until the checker has no FAIL and the search finds nothing.

## Install
```sh
git clone https://github.com/mrigankad/use-case-cards ~/.claude/skills/use-case-cards
```
Restart Claude Code, then ask for it by name or run `/use-case-cards`.

## Check the output
Every run ends with a checker pass. You can also run it yourself, no dependencies:
```sh
python scripts/check_cards.py scripts/examples/cards.bad.json
```

## The rules (16)
| # | Rule |
|---|---|
| 1 | Descriptor replaces the client name |
| 2 | Industry comes from the fixed list |
| 3 | The problem is in the client's operating terms |
| 4 | The build names the system and its main capability |
| 5 | The outcome is a number with a baseline and a period |
| 6 | No number in the source, no number on the card |
| 7 | The stack lists real components, six at most |
| 8 | Titles are unique and say the problem and the fix |
| 9 | Legal suffixes are a leak signal |
| 10 | Cities and sites only at a broad level |
| 11 | Year, not date |
| 12 | Each card is 40 to 130 words |
| 13 | Dense type, never stretched cards |
| 14 | Type carries the card, no filler images |
| 15 | Search the artefact, not only the file |
| 16 | Plain words and no dashes |

Full rules with examples are in [SKILL.md](SKILL.md).

## Repo layout
| Path | What |
|---|---|
| `SKILL.md` | the skill Claude loads |
| `references/card-template.md` | card template |
| `references/descriptor-guide.md` | descriptor guide |
| `references/outcome-rules.md` | outcome rules |
| `scripts/check_cards.py` | output checker |

## Part of a set
One of a family of Claude Code skills that ship with a checker and a designed README. See also [humanize](https://github.com/mrigankad/humanize).

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md).

## License
[MIT](LICENSE)
