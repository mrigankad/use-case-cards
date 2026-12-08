# Outcome rules

The outcome is the line a buyer remembers. It must be a number that the client's own source supports, with its baseline and its period.

## The shape
`[metric] [from baseline] to [result] [over period]`

| Good | Parts present |
|---|---|
| "Inspection time per seam fell from 40 minutes to 9 over six months." | metric, baseline, result, period |
| "Unplanned outages per feeder fell 22% against the prior year over one winter season." | metric, change, comparison, period |
| "Report drafting time fell from 15 working days to 4 across the first 120 reports." | metric, baseline, result, scope |
| "Manual keying per claim fell from 11 minutes to 3 in the first quarter." | metric, baseline, result, period |

A figure with a unit and no baseline is weaker but usable, for example "Cut 120 hours of manual checks a month". The checker warns when the baseline words are missing.

## Vague outcomes and their fixes

| Vague (FAIL, no number) | Ask for | Fixed form (needs source number) |
|---|---|---|
| "Improved efficiency." | the measure that moved | "Inspection time per seam fell from 40 to 9 minutes." |
| "Significantly reduced costs." | the cost and its size | "Rework cost fell 14% in the first year." |
| "Streamlined operations." | what took less time | "Batch release review fell from 24 hours to 6." |
| "Greater visibility." | what can now be seen, and how often | "Fault alerts reached the control room in under 2 minutes, down from 30." |
| "Happier customers." | a score with its scale | "Claim satisfaction rose from 3.1 to 4.4 out of 5." |

If the source has only the vague version, the card goes on the hold list.

## The source test
Before a number goes on a card, the user must be able to point to where it came from: a report, a dashboard export, a signed-off closure note, or a figure the delivery lead confirmed. Write the source in the hold list or the card notes, not on the card.

Never:
- round a figure up ("about 40%" for 38.6%)
- average across projects to make one card
- convert units to make a bigger number (hours to days, rupees to dollars)
- use a pilot figure as a production figure without saying so
- use a best-month figure as a yearly figure

## Hold list
A project goes on the hold list when:
- the source has no number for the outcome
- the number exists but the client has not cleared it for publication
- the outcome depends on a figure that is still being measured

The hold list holds one line per project: id, sector, the missing item and who can supply it. The library gets the cards with numbers, and the hold list is reviewed each month.

## Vague words the checker watches
Efficiency, better, significantly, enhanced, streamlined, faster, more accurate, greater visibility, increased productivity, happier, seamless, great results, positive impact. With a number next to them they are a WARN. Without a number they are a FAIL.
