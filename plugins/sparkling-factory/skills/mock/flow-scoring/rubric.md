# Flow scoring rubric

Ratings run 1–5. On simple, easy and flexible 5 is best; on complex 1 is best. Every rating comes from the measures in §1, and a rating without its measures doesn't count. A flow at its minimum taps (plus the allowance) with nothing to puzzle over rates 5. It doesn't also have to be elegant.

## 1. Record per scenario

| Measure | How to count |
|---|---|
| **minTaps** | Write it from the goal alone, before walking the design, and use the same number for every version. Per person: 1 for each intent the goal needs (ask, agree, send, got it, end, change) + 1 for each piece of information no saved setting or default can supply (a new address, a time, a price). |
| **taps** | The activations on the path THIS persona actually takes, all people summed, including the persona's likely slips and their recovery. 1 = a button, link, chip, row, toggle, picker change or opened sheet. A text field is 1. Reading, scrolling and anything done outside the product are 0. |
| **allowance** | +1 per person for one confirm that protects money, personal data or something hard to undo: it commits them to pay, or it reveals a name, phone or address. |
| **handoffs** | Each time the turn passes between people. *Extra* = a handoff the goal doesn't need (a confirm by the first person after the second has already agreed exactly). |
| **decisions** | Choices between 2 or more options. *Extra* = beyond those the setup requires. A right default counts 0. |
| **hesitations** | Moments where THIS persona would pause or be unsure what will happen, whose turn it is or what was agreed. Quote the words or the missing words, e.g. `"Cancel": Sam reads it as "close"`. No quote, no count. Each cause counts once. |
| **readLoad** | The words the person must read at a step to act correctly. Light ≤ 15, medium 16–30, heavy > 30. |
| **deadEnds** | A state where the person who must act has no control that leads toward the goal. They must leave, restart, or ask the other side in free text to fix the record. |
| **wrongStateRisks** | A plausible path (a slip, a double tap on a lag, a race, a reflex tap) after which the product shows something untrue: agreed without both yeses; a time or price unlike the one discussed; done while it isn't; ended with the other side not told. Count each distinct risk once. |
| **extraConcepts** | States, sub-states, flags or branches the person must understand that the goal doesn't need ("held" vs "confirmed", "sent" vs "received" left for them to tell apart). Each state that doesn't say whose turn it is also counts. |
| **restarts** | Steps redone, or fields and choices re-entered, after a change or a slip. *Undoable* = until something is sent, every tap that changes the outcome can be taken back, with Undo or one obvious way back. |

**excessTaps = taps − minTaps − allowance** (never below 0).

## 2. Ratings: take the lowest row with at least one condition met

Simple and flexible are rated per scenario. Easy and complex are rated per person, and the scenario takes the worse of the two (note both). **Gate:** any dead end or wrong-state risk means no rating can be 5 (complex can't be 1).

| | **Simple** | **Easy** (per person) | **Flexible** (if the setup has no change, rate the recovery from this persona's likeliest slip) |
|---|---|---|---|
| **5** | excess 0, extra decisions 0, extra handoffs 0 | 0 hesitations, light at every step | Done in place, undoable; 0 restarts, dead ends, wrong-state risks |
| **4** | excess 1–2, or 1 extra decision | 1 hesitation resolved on the same screen, or medium load at one step | 1 field or choice re-entered, or a tap that changes the outcome has no Undo but a clear way back in ≤ 2 taps |
| **3** | excess 3–4, or 2 extra decisions, or 1 extra handoff | 2 hesitations, or 1 needing another line, sheet or scroll, or medium at 2+ steps, or heavy at one | One step restarted or ≥ 2 re-entered, or the only way back is free text to the other side, or 1 wrong-state risk the next screen shows and fixes |
| **2** | excess 5–7, or 3 extra decisions, or 2 extra handoffs | 3–4 hesitations, or 1 settled only by asking the other side, or heavy at 2+ steps | Everything is ended and started again, or 1 dead end, or 1 wrong-state risk that lasts until noticed |
| **1** | excess ≥ 8, or ≥ 4 extra decisions, or ≥ 3 extra handoffs, or goal unreachable | ≥ 5 hesitations, or this persona would likely tap the wrong action (end instead of keep, agree instead of counter) or give up | Can't be recorded (the record stays untrue or the outcome is lost), or ≥ 2 dead ends or lasting wrong-state risks |

**Complex** (per person; lower is better): **1** = 0 extra concepts, and every state shows whose turn it is and what was agreed · **2** = 1 extra concept · **3** = 2–3, or one branch where both options look right to this persona · **4** = 4–5, or the person must understand a wrong-state risk in order to avoid it · **5** = ≥ 6, or the person needs a rule shown nowhere on screen (a deadline, an automatic step) to act correctly.

**Headline** = the mean of simple, easy and flexible (higher is better). Complex is reported beside it, not in it.

## 3. Report line and a worked minimum

`ID | minTaps · taps · allowance · excess | handoffs (extra) | decisions (extra) | hesitations "…" | readLoad | deadEnds | wrong-state risks | extra concepts | restarts → S_ E_ F_ C_`

**A1:** minTaps 4: Sam taps Book (1) and enters the party size and the time, which no default can supply (2); Lee taps Confirm (1). Allowance 1: Sam's booking reveals a name and phone and commits to a table. At 5 taps with nothing extra, simple is 5. A Confirm that asks a second question protecting nothing puts the excess at 1, and simple drops to 4. Raters who differ by more than 1 compare their measures, not their impressions.
