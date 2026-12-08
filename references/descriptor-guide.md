# Descriptor guide

A descriptor replaces the client's name with a description a buyer can place: sector, size or rank, and region at a broad level. It must be specific enough to be believed and general enough that no reader can find the client from it.

## Descriptor patterns

| Pattern | Use when | Example |
|---|---|---|
| a top-N [sector] [firm type] | the client ranks in a known list | "a top-5 auto maker" |
| a [size] [sector] [firm type] | size is the buyer's concern | "a mid-size generic drug maker" |
| a [region] [sector] [firm type] | the region matters, and it is wide | "a regional private bank", "a national grocery chain" |
| a [sector] [body] in [broad region] | a public body | "a state power utility", "a national transport agency" |

Keep the descriptor to one line. Do not stack two descriptors ("a top-5 regional bank and insurer"), because the pair narrows the field.

## Replacement method
1. List every identifier in the source project: legal name, short name, brand, parent, subsidiaries, plant or site names, project codenames, internal system names, people's names, and any URL.
2. Replace each with the descriptor for its sector and size.
3. Replace each city or site with a region, or drop it.
4. Read the card aloud as a stranger would. If you can name the client after reading, the card is not ready.
5. Add every identifier from step 1 to the deny-list, including the variants (with and without "Ltd", with and without the parent name).

## Worked replacements

| Before (source) | After (card) |
|---|---|
| "Built a warranty engine for Bluefin Rail Ltd in Coimbatore." | "Built a warranty engine for a national rolling-stock operator." |
| "Delivered the reject model at Kestrel Pharma's Hyderabad plant." | "Delivered a reject model at a mid-size generic drug maker's plant in South Asia." |
| "Helped Mercator Bank cut claim keying." | "Helped a regional private bank cut claim keying." |
| "Project Osprey for Harrow Grid's substations." | "A feeder ranking model for a state power utility." |

The last row drops the codename entirely. Codenames are identifiers too, even when they sound generic.

## The deny-list
- One term per line in `deny-list.txt`. Lines starting with # are comments.
- Keep the real deny-list out of the repository, out of the Paper file and out of any export. The checker reads it, and the card library never shows it.
- Add the short form and the legal form. "Harrow Grid" and "Harrow Grid Ltd" are two lines unless the checker's suffix rule already catches the second.
- Review the list with the account owner before a new card batch goes out. A new client name can be a term the list has never seen.

## Words that betray a client
- Legal suffixes: Ltd, Limited, Inc, Pvt, LLC, LLP, GmbH, Corp, PLC, Pte.
- Sites and offices: a plant name, a building name, a campus, a branch code.
- Internal names: system names, team names, a named programme ("Project Osprey").
- Website domains and email domains.
- Exact dates and small-town names.
