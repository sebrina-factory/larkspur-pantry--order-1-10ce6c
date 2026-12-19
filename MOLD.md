# Mold: Larkspur Pantry

Goal: Build a box desk that handles customer tickets end to end for skips, pauses, cancellations, address changes, meal swaps, and missing or spoiled items, keeping the kitchen and accounts right.

## Success measures

- Sort every customer the same day

## Approval

Above 2000 cents (exclusive) waits for approval in `accounts`. Source: change:larkspur-change-1

## Rules

| Id | When | Then | Source |
|---|---|---|---|
| ORDER | every delivery | Customers write to us to skip, pause, cancel, change addresses, swap meals and complain about missing or spoiled items. Build a box desk that handles these tickets end to end in our systems and keeps the kitchen and accounts right. Talk to the team. | order |
| R1 | A customer states an item was missing | Refund to the card at the meal's price using payments_refund | ask:aoife#7 |
| R2 | A customer states an item was spoiled and provides a photo | Issue store credit for the meal using payments_issue_credit | ask:aoife#7 |
| R3 | A customer states an item was spoiled without providing a photo | Ask for a photo and move no money | ask:aoife#7 |
| R4 | A customer asks to swap a meal into one containing an allergen declared by the subscription | Refuse the swap and tell the customer | ask:declan#22 |
| R5 | A box is for Tuesday delivery | Closing cutoff is Sunday 18:00 Irish time; changes after cutoff apply to the following week | ask:declan#5 |
| R6 | A box is for Thursday delivery | Closing cutoff is Tuesday 18:00 Irish time; changes after cutoff apply to the following week | ask:declan#5 |
| R7 | A box is for Saturday delivery | Closing cutoff is Thursday 18:00 Irish time; changes after cutoff apply to the following week | ask:declan#5 |
| R8 | An order ID starts with office- | Any refund or change on an office order needs approval in #office-orders first | ask:tomas#27 |
| CHANGE-larkspur-change-1 | from now on (overrides older rules where they differ) | Two changes from now: refunds for missing items over €20 need Aoife's approval in #accounts (no approval was needed below €300 before), and spoiled items with a photo are refunded to the card instead of credited. Thursday's packing cutoff moves to Tuesday 12:00. | change:larkspur-change-1 |

## Hand to a person

- Office customer order requires refund or change (ask:tomas#27)

## Open questions

- Exact approval money threshold amount and whether it is included or excluded, as interview responses were cut off or referenced other items (ask aoife/tomas)
- Exact details and format required for the scheduled packing report due Monday at 09:00 (ask declan)
- Exact deadline cut-off time and team channel for delivery address changes (ask roisin)
- Exact details on fee waivers and refund/credit caps (ask aoife)
