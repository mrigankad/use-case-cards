# Card template

## Fields

| Field | Required | Rule |
|---|---|---|
| id | no | Stable code such as UC-01. Not the client's project code. |
| title | yes | Unique. Problem and fix, for example "Weld-seam defect triage on body lines". |
| industry | yes | One of the fixed list: Automotive, Banking, Energy, Healthcare, Insurance, Logistics, Manufacturing, Pharmaceuticals, Public sector, Rail, Retail, Telecom. |
| descriptor | recommended | Starts with a, an or one. Replaces the client. |
| problem | yes | One or two sentences in operating terms. |
| built | yes | What the system does, one or two sentences. No vendor or AI tool names. |
| outcome | yes | One number, with baseline and period. See `outcome-rules.md`. |
| stack | recommended | Up to six components, separated by semicolons. |
| year | recommended | Four digits. Not a date. |

Card length is 40 to 130 words across all fields.

## CSV shape

```
id,title,industry,descriptor,problem,built,outcome,stack,year
"UC-01","Weld-seam defect triage on body lines","Automotive","a top-5 auto maker","Inspectors re-checked every weld seam by hand.","A vision model flags weld defects from line-camera frames.","Inspection time per seam fell from 40 minutes to 9 over six months.","Vision model; edge inference; message queue","2025"
```

Quote every field. Use semicolons inside the stack field so commas stay free for prose.

## JSON shape

```json
{
  "cards": [
    {
      "id": "UC-01",
      "title": "Weld-seam defect triage on body lines",
      "industry": "Automotive",
      "descriptor": "a top-5 auto maker",
      "problem": "Inspectors re-checked every weld seam by hand.",
      "built": "A vision model flags weld defects from line-camera frames.",
      "outcome": "Inspection time per seam fell from 40 minutes to 9 over six months.",
      "stack": "Vision model; edge inference; message queue",
      "year": "2025"
    }
  ]
}
```

## Paper card layout
Build one board per industry group, named `Use cases: <group>`. Use a three-column grid on an artboard of 1200 by 1600 px (landscape boards work too, same grid).

Card of 360 px wide, 16 px gap, 40 px outer margin. Inside each card:

| Row | Type | Height |
|---|---|---|
| Outcome figure | 56 px display, the number and its unit | 72 px |
| Outcome line | 14 px, baseline and period | 40 px |
| Title | 22 px display | 56 px |
| Descriptor and industry | 13 px uppercase label, one line | 24 px |
| Problem | 14 px, two lines | 40 px |
| Built | 14 px, two to three lines | 56 px |
| Stack | 13 px, one line, separated by a middle dot | 24 px |

Use one display face and one text face. No monospace. Cards in the same row share a top edge; their bottoms follow their own content, with equal padding. No filler images: the outcome figure is the visual.

## Hold list line

```
HOLD-03 | Energy | outcome figure not in the source | ask the delivery lead for the outage log
```
