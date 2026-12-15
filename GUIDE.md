# The guide: one booking app, as a chat

One restaurant wants guests to book a table on their phone, and the host to see the evening on a laptop. This is the chat that built it, in a trial of the plugin, shortened: what was typed, what came back, and in a small grey line what ran in the background.
What each step caught is real. You write the way you'd text a colleague; the main chat picks the skill.

## Setup

**You:** /sparkling-factory:setup

**Claude:** Empty folder. Four questions, each with my guess. First: what is it, and who uses it?

**You:** booking app for a restaurant. guests on a phone, the host on a laptop

**Claude:** How is it started and checked? My guess: nothing yet, the first build fills it in.

**You:** nothing yet

**Claude:** What's off limits?

**You:** other apps run on this mac, dont touch them. nothing leaves this computer, no texts no payments

**Claude:** Where do you look at results? (a) Here on this Mac, the guest at phone size (recommended: nothing to set up) · (b) on your own phone too: then it needs an address the phone can open

**You:** a

**Claude:** Here's every file I'd add, nothing overwritten. Write them?

**You:** yes

**Claude:** No commit yet, and agents build from one. Make these files the first commit? (a) Yes (recommended) · (b) not now: decisions and mocks work, builds don't

**You:** a

<sub>`→ setup`</sub>

**You:** /sparkling-factory:start

**Claude:** Nothing built, nothing waiting for you. What's the first wish?

<sub>`→ start`</sub>

## A wish becomes questions

**You:** guests book a table on their phone and the host sees the evenings tables on a laptop

**Claude:** A booking page and a host page, no texts or e-mails. One question first:

> **BK-1: booked at once, or does the host say yes?** Friday, 5 pm: someone books for two, someone for ten.
> (a) At once for small groups, bigger ones wait for the host (recommended: couples get an answer now, the host keeps the big tables) · (b) everything at once · (c) the host accepts each one

<sub>`→ decide`</sub>

**You:** bk1 a but 8 or more. we get 7s all the time

**Claude:** Logged in your words. BK-2: (a) the app picks the table and the host can move it (recommended: "you're booked" must mean a real table) · (b) the app only counts seats

**You:** a. can guests pick the table? people always ask for the window

**Claude:** That's its own question. BK-3: (a) "by the window" or "anywhere", the window offered only when one is really free (recommended) · (b) a wish the host tries to keep · (c) tap a table on a floor plan

**You:** a

<sub>`→ decide`</sub>

## A second opinion

**You:** what do we do when people are 15 min late? thats where we lose money on a friday. ask both

**Claude:** They agree, apart: hold every table 15 minutes, and the app never gives a table away by itself, because the guests may be sitting there and "Arrived" forgotten. Only Claude thought of an "I'm running late" button; only Codex saw that how long a booking lasts must be settled first. Both are questions now; this one first.

> **LATE-1:** (a) an "I'm running late" button, the host decides after 15 minutes (recommended) · (b) the host decides, no button · (c) the app gives the table away at 15 minutes

<sub>`→ second-opinion: Claude and Codex, apart, then one note`</sub>

**You:** a. fridays there are always people at the door

## The mock

**You:** ok mock it. phone and laptop

**Claude:** No app yet, so no look to copy. A screenshot of something whose look you like?

**You:** ~/Desktop/our-website.png

**Claude:** One file, `docs/factory/mocks/booking/index.html`: the guest on a phone, the host on a laptop. Eight paths in a small window, each a short story. Open it in a browser and press Next.

<sub>`→ mock`</sub>

**You:** C2 - if i tap give away by mistake on a busy night im screwed

**Claude:** True. "Give away" now has Undo, as path C3. Reload.

<sub>`→ mock: the same file, changed`</sub>

## From the mock to a build

**You:** looks safe. build it

**Claude:** The plan page found what the mock hides: there a table empties itself; in the app the host needs "They've left". There's no app yet, and what it's built with is hard to change later:

> **STACK-1: what's it built with?** (a) Node and TypeScript, few extras (recommended: little to install, easy for agents to test) · (b) something you already know: name it

**You:** a

**Claude:**

> **GO-1: build it?** One builder lays the base alone, because two guests can tap the last table at once; then the guest's and the host's screens side by side. (a) Go (recommended) · (b) change the plan page first · (c) not now

<sub>`→ mock part 5: the plan page · decide`</sub>

**You:** a go. max 4 agents at once

**Claude:** Started: the base, a bit over an hour. I'll say when there's something to open.

<sub>`→ brief: a builder (a general-purpose agent) in its own worktree, then two side by side`</sub>

**Claude:** Built, all tests green. Two checks found what the tests didn't. An allergy note is lost after a dropped connection, and "your table is kept" is said about a table others sit at. Cancellations vanish without a word, and the host page says "Nothing needs you now" while people wait for an overdue table. All four are being fixed.

<sub>`→ blind-reviewer · walker · brief: the fixes`</sub>

**Claude:** Fixed. Open it: the guest at `localhost:8500`, the host at `/host`.

## The merge

**You:** looked at it, like it. merge?

**Claude:** Ready: both sides and the four fixes. Should ops prepare the merge? (a) Yes (recommended) · (b) I look again first

**You:** a

<sub>`→ ops prepares the merge`</sub>

**Claude:**

> **MRG-1: merge `feature/booking` into main?** Its tip, files and checks as ops found them: only the app and its tests, all green. (a) Merge (recommended) · (b) not yet · (c) back to the builder

**You:** mrg1 a

<sub>`→ ops merges; Claude Code asks you once more`</sub>

## A bug from a phone

**You:** my booking is gone!!

**Claude:** Probably still there. I only read, nothing changed: two bookings outside the sample evening, both saved. Which is yours?

<sub>`→ debug`</sub>

**You:** the 21:30 one. closed the page on my phone, opened the app again, nothing. guests do that all the time. fix it

**Claude:** That's the gap: a guest who closes the page can't find the booking again. Nobody had walked "come back tomorrow". Fixing it.

<sub>`→ brief: a fix in its own worktree`</sub>

**You:** another one. picked saturday, it says somebody was faster. nobody was. now its stuck

**Claude:** It was you: your own Friday 21:00 booking was still chosen when you went back, and the page blamed somebody else. Both faults seen happening, both fixed. Try it on your phone before their merge question, MRG-2.

<sub>`→ debug, then a builder`</sub>

<a id="a-night"></a>

## Night Shift

<picture>
  <source media="(max-width: 640px)" srcset="assets/night-shift-mobile.svg">
  <img src="assets/night-shift.svg" alt="Example timeline above the booking trial report. At 05:37 the owner had 213 passing tests, six logged decisions, no merges overnight and a question about phone bookings.">
</picture>

The timeline illustrates how a shift can unfold. The report below it summarises this trial.

Keep the computer awake and Claude Code open. This trial used the earlier phrase “dark mode”, which still works. You can now say “start the night shift”.

**You:** going to sleep. dark mode for the booking

**Claude:** On until 07:00. Goes on: the open faults, the reviewers' leftovers, the mock against the app. Waits for you: merges, anything that can't be undone, questions of taste. At most 8 agents, 2 at once. Two are working already.

<sub>`→ night-shift · Shift Plan`</sub>

**You:** resume

**Claude:** Going on where the usage limit stopped it.

<sub>`→ after a usage limit Claude Code usually goes on by itself; "resume" is for when it didn't`</sub>

**Claude:** The night ended at 05:37, nothing merged. One branch, `night-days`: Undo for "Arrived", "They've left", the coming evenings, a host sign-in strangers can't lock. 213 tests pass. Six decisions taken in your place, each in the log with its reason, each can be taken back. For you: MRG-3, which also holds MRG-2's two fixes, and PHONE-1: may the host enter bookings taken on the phone?

<sub>`→ night-shift · Morning Report and Decision Log · ops shows the branch running`</sub>

**You:** Mrg-3 a

<sub>`→ ops merges`</sub>

## A file from outside

**You:** phone bookings, my notes from the restaurant: ~/Downloads/phone-bookings.pdf. check it against what we have

**Claude:** Copied unchanged to `docs/factory/sources/2026-12-14-phone-bookings.pdf`; your original stays where it is. Read it whole: it answers PHONE-1 and touches BK-1. Ask both? (a) Yes (recommended: it changes a decision) · (b) I go through it alone

<sub>`→ second-opinion: a document from outside`</sub>

The same goes for a brief, a spec or your own ideas: give the path. A file you've put into `docs/factory/sources/` yourself is used there.

## What you can say

Everything above, with what runs behind it and where the result lands: [the reference table](REFERENCE.md#what-you-say-and-what-runs).
