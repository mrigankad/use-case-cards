---
name: use-case-cards
description: |
  Turns a list of delivered client projects into NDA-safe use-case cards: industry, problem, what was built, a measured outcome and the stack, with client names replaced by descriptors such as "a top-5 auto maker".
  Builds the card library as a grid in Paper and runs a checker on the card list for leaked client names, missing or vague outcomes and duplicate titles.
  Use when someone says "use-case cards", "case study cards", "client work library", "anonymised case studies", "NDA-safe case studies", or hands over a list of delivered projects to show publicly.
metadata:
  version: "1.0.0"
---

# Use-case cards

## Why it exists
Delivered client work is the strongest sales material a services firm has, and it is the easiest to leak. A card that names the client, its parent company, a project codename or a city where three companies operate has broken an NDA, even when the rest of the card is good. A card with no number, or with "improved efficiency", says nothing a buyer can use. This skill turns a project list into cards that a buyer can read, that carry a measured result, and that pass a leak scan before they reach a board.

Two things separate a usable card from a press release:
- **A descriptor, not a name.** "A top-5 auto maker" is specific enough to trust and safe to publish.
- **A number with a baseline.** "Inspection time from 40 minutes to 9" is a result. "Faster inspection" is marketing.

The library is also a sales tool for the people who never read the case study. A buyer scanning a grid of eight cards decides in seconds whether a sector, a problem and a figure match their own. If the card cannot survive that scan, the fix is in the card, not in the layout.

## Working rules
- The output is a card library: a card list (CSV or JSON), a deny-list file, a Paper grid of cards, and the checker report. Do not write prose case studies here; the case-study skills handle long form.
- Client names, parent companies, subsidiaries, project codenames and internal system names never appear in a card, a file name, an alt text or a comment on the board.
- Board and file names use the industry group or the card id, never a client or project name.
- An outcome number is kept only if the user gave it in the source. Never estimate, round up, convert units or average. If there is no number, the card goes on the hold list, not the library.
- Every card has an industry from the fixed list, a problem, what was built, one outcome with a number, and a stack of up to six items.
- Use the same descriptor vocabulary across all cards so the library reads as one set.
- No AI tool name appears as the maker of a card, a build or an image.
- Paper is the design tool. Call `get_guide` with topic `paper-mcp-instructions` once per session, and `get_font_family_info` before the first typographic style.
- A card is a summary of work the client already accepted. It never adds a claim the source does not make, and it never describes a client's plans, pricing or contract terms.
- The deny-list is an input to the work, not an output. It is read by the checker and never printed on a board, in a PDF or in a card.
- Titles describe the problem and the fix. They do not describe the client, and they do not repeat a descriptor.
- Descriptors stay the same across the library. If "a national rolling-stock operator" appears on one card, the same operator type does not become "a national railway" on another.
- Cards are reviewed in batches of ten or fewer. A batch that passes the checker still goes to the account owner for a read before it leaves the team.

## How to work
1. **Read the source list.** Note each project's industry, problem, build, result and stack. Mark which results have a number in the source and which do not.
2. **Build the deny-list.** Collect every name that must not appear: client legal names, short names, parent companies, subsidiaries, codenames, internal system names, and any site or city that would identify the client. Save it as `deny-list.txt`, one term per line, using `references/descriptor-guide.md` as the guide.
3. **Write each descriptor.** Replace the client with "a top-5 auto maker", "a regional private bank", "a state power utility" and so on. Keep the size and the sector, drop the identity.
4. **Write the card fields** following `references/card-template.md`. Keep the problem and the build to one or two sentences each. Write the problem before the build, so the build answers a stated need. Leave the outcome until last, once the numbers are confirmed against the source.
5. **Write the outcome.** Use the pattern "metric, from baseline to result, over period". Keep it in the card only if the number is in the source. Otherwise move the project to the hold list with a note.
6. **Save the card list** as `cards.csv` or `cards.json` and run the checker: `python scripts/check_cards.py cards.csv --deny deny-list.txt`. Fix every FAIL. Decide each WARN and note the reason.
7. **Build the Paper grid.** Create one artboard per industry group, or one board for the full set, with cards of equal size in a three-column grid. Use `references/layout-and-paper.md` for sizes and type.
8. **Screenshot each board** with `get_screenshot` and check for clipped text, unequal card heights and any name that slipped into a layer name.
9. **Check and fix pass.** Re-run the checker on the final card list, search the Paper file's layer names and text for every deny-list term, then `export` and call `finish_working_on_nodes`. Repeat until the checker has no FAIL and the search finds nothing.

## Output spec
- **Card list**: `cards.csv` or `cards.json` with the fields in `references/card-template.md`.
- **Deny-list**: `deny-list.txt`, kept out of any public export.
- **Hold list**: the projects without a numeric outcome, with one line each on what is missing.
- **Paper library**: one board per industry group, or one board for all, named `Use cases: <group>`.
- **Cover line**: one sentence above the grid saying how many delivered projects the library draws on, with no client detail.
- **Check**: the checker score, each WARN kept with a reason, and confirmation that the deny-list search on the Paper file returned nothing.
- **Review note**: one line per batch saying who read it for NDA safety and the date. The file stays private; the note is for the audit trail.

## 1. Descriptor replaces the client name
Before: "Built a warranty claims engine for Bluefin Rail Ltd."
After: "Built a warranty claims engine for a national rolling-stock operator."
Keep the sector and the scale. Drop the name, the parent and the city.

## 2. Industry comes from the fixed list
Before: "Industry: heavy vehicles and things."
After: "Industry: Automotive." The checker warns on any value outside its default list, so new sectors are added to the script before use.

## 3. The problem is in the client's operating terms
Before: "The client needed digital transformation."
After: "Inspectors re-checked every weld seam by hand, so a line stopped for two shifts a month."
One or two sentences. Name the operational pain, not the strategy.

## 4. The build names the system and its main capability
Before: "We delivered an AI-powered platform."
After: "A vision model that flags weld defects from line-camera frames and routes each one to the inspector's queue."
Name what the system does. Leave out vendor names and AI tool names.

## 5. The outcome is a number with a baseline and a period
Before: "Significantly improved inspection efficiency."
After: "Inspection time per seam fell from 40 minutes to 9 over the first six months."
A digit is required. A vague phrase next to a digit is a WARN.

## 6. No number in the source, no number on the card
Before: the source says "the team was very happy", and the card says "saved about 30%".
After: the project moves to the hold list with the note "outcome figure not provided, ask the delivery lead".
Rounding, averaging and unit conversion all count as invention.

## 7. The stack lists real components, six at most
Before: nine items, including internal code names and two tools that were only used for the prototype.
After: "Vision model, edge inference, message queue, inspector web app, PostgreSQL." Five items, all in production.

## 8. Titles are unique and say the problem and the fix
Before: "Case study 4" and "Manufacturing solution".
After: "Weld-seam defect triage on body lines". Duplicate titles are a FAIL because a buyer cannot tell two cards apart.

## 9. Legal suffixes are a leak signal
Before: "Ltd", "Inc", "Pvt", "GmbH", "LLC", "plc" in any field.
After: the descriptor only, with no suffix. A legal suffix anywhere in a card is a FAIL, because it points to a legal entity.

## 10. Cities and sites only at a broad level
Before: "a plant in a town of 4,000 people near the border".
After: "a plant in western Europe" or "a plant in South Asia". The more precise the place, the easier the client is to find. Keep the region, drop the town.

## 11. Year, not date
Before: "Delivered 14 March 2025, go-live 2 June."
After: "Delivered 2025." Exact dates are a fingerprint. The checker warns on full dates.

## 12. Each card is 40 to 130 words
Before: a card with a 300-word narrative and four outcome bullets.
After: a card with five fields, each one or two sentences, and one outcome line. Long narrative belongs in a case study, not a card.

## 13. Dense type, never stretched cards
Before: cards 600 px tall with the text spread out to fill the height.
After: cards sized to their content in the grid, with field rows at 32 to 40 px. Equal card width matters; equal height comes from the tallest card in its row, not from padding.

## 14. Type carries the card, no filler images
Before: a generic factory photo on every card, repeated.
After: the outcome figure set large (56 px) at the top of the card, then the descriptor and the title. A repeated stock photo tells the buyer nothing and can carry a client's own photo rights.

## 15. Search the artefact, not only the file
Before: the card list passes the checker, and the Paper layer named "Kestrel weld pilot" goes out in the PDF.
After: after export, search the Paper file's layer names, text and any alt text for every deny-list term. The check is on the artefact that leaves the building.

## 16. Plain words and no dashes
Before: "Next-generation, seamless, robust inspection."
After: "Inspection time per seam fell from 40 minutes to 9."
The checker fails em and en dashes and warns on banned words. Use commas, colons or full stops.

## When not to act
- The source list is missing the delivery lead's name or the account owner's sign-off. Stop and ask who can clear the cards for publication.
- The user asks for a card on a live project that has not closed. Hold it until the outcome is measured on production data.
- The user asks to add a figure "that sounds right". Refuse the figure and offer the hold list instead.
- The project is covered by an NDA that bars even anonymised descriptions. Stop and ask the account owner for written clearance before drafting.
- The user wants the card to name the client because the client has approved it. Record the approval in the card list and ask the user to keep the approval in the file, then run the checker without the client term on the deny-list.
- There are fewer than three projects with a numeric outcome. Build the library later and say so.
- The request is for a long case study. Use the case-study skills.
- The request is to publish the cards straight to a website or a public feed. Build the library, then hand it to the owner of the publishing channel for their own review.

## What to return
- The card list path, the deny-list path and the hold list.
- The checker score, for example "Score: 94/100", with each kept WARN and one sentence on why.
- The Paper board names and the search result for deny-list terms.
- Number of cards in the library and number on hold.
- The hold list, one line per project, with the missing item and who can supply it.
- The descriptor list in use, so the next batch reuses the same wording for the same kind of client.
- The review note for the batch, with the reviewer's role and the date.

## References
- `references/descriptor-guide.md`: descriptor patterns, the deny-list rules and worked replacements.
- `references/outcome-rules.md`: outcome formats, the source test, vague phrases and the hold list.
- `references/card-template.md`: field definitions, the CSV and JSON shapes and the Paper card layout.
- `scripts/check_cards.py`: dependency-free checker for CSV or JSON cards. Run `python -I scripts/check_cards.py cards.csv --deny deny-list.txt`. Samples are in `scripts/examples/`.
