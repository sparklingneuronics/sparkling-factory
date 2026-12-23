---
name: decide
description: Ask the owner for one decision properly, and write it down - a code, a concrete scenario, options with their cost, a recommendation, then a log entry in the owner's words. Use whenever the owner has to choose between options in a project that uses Sparkling Factory, and when an answer such as "CHK-2 (a)" comes back.
---

# One decision at a time

## Is it a question for the owner?

- **Yes:** anything that changes what users see or can do, costs money, is hard to undo, removes something that works, or is a matter of taste.
- **No:** wording, a small technical choice, a rare corner case. Take the simplest, and mention it in the report.
- **About how something looks or flows?** Don't describe options in words. Use `mock`.
- **Shapes the product, or is hard to undo?** Research it first, or use `second-opinion`.

## Ask

One question per message. If there are more, say "1 of 3" and wait.

> **CHK-2: the checkout on one page, or step by step?**
> Sam is on the bus, with four things in the cart and one hand free for the phone. In the mock, walk A1 and B1 in both variants.
>
> **(a) One page, variant 1 (recommended).** It's five fields and a card, and if the card is declined (B1), everything else is still in sight. What it can't do is look short: on a phone it's a long page. About the same to build as (b).
>
> **(b) Step by step: delivery, payment, review (variant 2).** Little to look at each time, and a mistake shows up right away. But it's two taps more, and correcting something means going back.

- **The code** is one to three letters for the topic, a hyphen and the next number. Look in `docs/factory/decisions.md` for the last one. Codes are never used twice.
- **The scenario** has a person and a situation, not a principle, in one or two sentences.
- **Each option** is on its own line: a bold label, then what it costs the user, then what it costs to build. Two or three options, also for a merge or a yes-or-no question (there (a) is the yes). One may be "leave it as it is".
- **The recommended option comes first, as (a), and is marked "(recommended)" in its label,** with one sentence on why and what it can't do. It is what's right for the user, not what's least work for you. The others follow as (b) and (c).

## Read the answer

- "CHK-2 a", "a" and "yes" after a single question are full answers. "Yes, but first…" isn't yet a yes.
- If the answer is unclear or fits two questions, ask in one line. Don't guess.
- The answer covers what it names, nothing next to it. If you need more, that's a new question.
- A question without an answer stays open. Don't plan or build on an assumed answer, and don't drop the question yourself. Only during Night Shift may you answer some of them, as that skill says.
- The owner may pick something that isn't on your list. That's often the best answer. Write it down as theirs.

## Write it down at once

In `docs/factory/decisions.md`: move the code out of **Open**, add a line to the **Index** (Code, Question, Decision, Who, Date, and **Undo**: how to take it back, in a few words; if the Index has no Undo column, add it, and old rows may stay empty). Write Undo as an action ("revert the commits of branch X"); `ops` adds the commit once it is merged. Then add the section:

```markdown
## CHK-2: the checkout on one page, or step by step?
**Background.** Why it came up, in two or three sentences.
**Options.** (a) … Cost: … (b) … Cost: …
**Decided: (a), by the owner, 2027-03-04:** "a, but put the total on the pay button"
```

**The owner's words stay word for word,** typos included. Your reading of them goes after the quote, marked as yours. If a later decision changes an earlier one, add a new code and a line "replaced by CHK-9" to the old one. Nothing is deleted.

Decisions you take in the owner's place, during Night Shift, have the same form, with "by the main chat" and the reasons.
