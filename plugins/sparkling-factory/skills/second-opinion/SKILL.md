---
name: second-opinion
description: Two minds on one question - Claude and Codex (or a second, fresh Claude agent) answer the same brief without seeing each other, then one note shows where they agree and disagree. Use for a choice that is hard to undo, an analysis the owner will decide on, a risky plan, a document from outside (a brief, a spec, a report), or when the owner says "ask both".
---

# Two minds

One model gives one confident answer, mistakes included. Two that can't see each other show you where the doubt is.

**Worth it** for the shape of a feature, an architecture, a price, a risky change. **Not** for a wording, a small fix or a fact you can look up. It costs two full answers and some of the owner's time, so say that you'd like to do it, unless they asked.

## 1. One brief

Write `docs/factory/minds/<date>-<topic>/brief.md`: the question, what's already decided (with codes), what to read, what the answer must contain (a recommendation, its cost, what would make it wrong), and the length. **Leave out your own opinion** and the owner's leaning. Otherwise you'll get it back twice.

## 2. Two answers, apart

Start both at the same time.

- **Claude:** a fresh agent on Opus, at high effort (xhigh for data, money or sign-in, as the table in factory rule 11 says), with the brief's path and "answer in your report, write no file".
- **Codex:** the skill `dispatch:codex`, from the separate plugin [dispatch](https://github.com/sparklingneuronics/sparkling-skills). It knows the commands, keeps Codex read-only, and remembers the conversation for later questions. Ask it, in the project's folder: *"Read <path of the brief> and answer it. Form your own view from the files. Don't read anything else in docs/factory/minds/."* Because the question is hard, ask for high effort.

- **A third reader,** if you have one: Dispatch also brings Gemini (`dispatch:agy`). Same brief, same rules, `answer-gemini.md`, and a column of its own in the note.

**Save no answer before all are finished.** Codex can read the folder, and an answer lying there is no longer a second opinion. Then save them as they came: `answer-claude.md` and `answer-codex.md`.

**No `dispatch:codex`?** Say so once and offer the [optional installation instructions](https://github.com/sparklingneuronics/sparkling-factory/blob/main/COMPATIBILITY.md#install-a-specialist). Until then, a second fresh Claude agent gets the same brief. Name its file `answer-claude-2.md`, and write in the note that both answers come from the same maker's model, so they may share the same mistakes.

## 3. One note

Write `joint.md` yourself, since neither answer is yours. One page:

- **The answer,** in two sentences.
- **Where they agree,** found separately.
- **Where they disagree:** a table with the point, Claude, Codex, who's right, and the evidence. Check facts in the code or at the source. Don't count votes, and don't split the difference.
- **Still open:** what neither could show.

If a disagreement decides the matter and the evidence doesn't settle it, show each one the other's argument, once, and ask what it would change. Then stop.

## 4. Ask

End with one question, through `decide`. Show the disagreement in it: the owner should see that the two didn't agree.

**As a reviewer:** for a change where a mistake would really hurt, Codex can also get the `blind-reviewer`'s brief. The same rule holds: it never sees the builder's report or the other review before its own is done.

## A document from outside

A brief, a spec or a report from somebody else, or the owner's own notes and ideas. The owner usually just gives its path in the chat: copy it unchanged to `docs/factory/sources/<date>-<name>` and say where it went. Copy, never move: the original stays theirs, and no command here deletes. A file already in that folder is used where it is. Read it whole yourself: summaries bend it. The brief for the two minds (part 1) then says what the project has today, which decisions it touches, and what to skip. Both minds go through it decision by decision: fits, fits if changed, conflicts, or fills a gap; then what it misses. Name each conflict with an earlier decision by its code: the owner may change that one too. After the owner's answers, write one table, "the document says / decided", and "everything else as written" or "everything else not taken". A newer version is compared with that table.

**Feedback from real users** goes into the same folder, word for word. Nothing is built from it until the owner asks.
