---
name: plan-first-talk
description: Makes a one-page plan for a first talk with a possible customer or client, with timed steps, the questions to ask, why each one matters and room for notes. Also turns notes copied from that page into a short summary. Use when the user asks for a call plan, call sheet, discovery call prep or questions for a new client, or pastes notes that start with "Notes from:" and hold [asked] and [not asked] lines.
---

# Plan a first talk

This skill does two jobs. Before the talk, make the page. After the talk, turn the notes into a summary.

## Before the talk: make the page

1. **Read what the user gave you.** You need who they are meeting and what the user sells or does. If you can't tell what the user sells or does, ask that one question. The start time, length and meeting link are optional.
2. **Start the plan.** Read [the question set](assets/base_talk.json) and copy it into a plan of your own. Then:
   - Add an `id` of 12 random letters and numbers. A new talk always gets a new `id`.
   - Fill in `name`, `org`, `start` and `join` if you have them. Leave out any you don't have.
   - Set `title` to "First talk with Sam at Sam's Bakery", using the real names.
   - Set `minutes` to the length of the talk, from 10 to 120. Change each step's `min` so they add up to it, with at least 1 minute each.

   Write `start` like `2027-01-05T10:00`. It has no time zone, so the page shows it in the time zone of the device that opens it. Add an offset, such as `2027-01-05T10:00-06:00`, when the user names a zone.
3. **Fit the plan to this person.**
   - Rewrite the questions in "Look for the leak" so they match the kind of business the person runs.
   - Change a "why" when you know something about the person that makes it clearer.
   - For a talk under 20 minutes, cut questions until about one is left for every two minutes.
   - Keep the last question, which sets the next day to talk.
4. **Check the plan** and fix anything that is off:
   - The steps' `min` values add up to `minutes`.
   - There are 2 to 7 steps, and each one has a name, a goal and at least one question.
   - Every question has `ask`, `why` and `listen`, and at least one question is marked `must`.
   - `join` starts with `https://`.
   - The only fields in curly brackets are `{name}`, `{org}` and `{minutes}`.
5. **Make the page.** Read [the page](references/page.md) and follow the note at its top. Write the result to `first-talk.html`.
6. **Hand over `first-talk.html`** as a file the user can open. Tell them in one or two sentences what you changed for this person, that their notes stay in the browser they type them in, and to copy their notes before they close the page. If they want it on a phone, tell them to open the file in the phone's browser, because a file preview may not run the clock or save notes.

To change a page you already made, keep its `id`, so the notes typed into it stay.

If you can't make files here, write the same plan as a table in the chat: step, minutes, question, why, listen for.

## What goes in the plan file

| Field | What it holds |
|---|---|
| `title`, `lead`, `after` | The heading, the one goal of the talk, and what to do when it ends |
| `id` | 12 random letters and numbers. It keeps this talk's notes apart from every other talk's |
| `minutes` | The length of the talk. The steps' `min` values must add up to it |
| `name`, `org`, `start`, `join` | Optional details about this talk |
| `steps` | 2 to 7 steps, each with `name`, `min`, `goal` and `questions` |
| `questions` | Each has `ask`, `why`, `listen` and `must` (true or false). `then` holds follow-ups. `each` holds a short list to go through |
| `ifs` | Pairs: what might happen, and what to say or do |

`{name}`, `{org}` and `{minutes}` in any line are filled in on the page.

## Rules for the questions

- Ask one thing per question, and one thing per line in an `each` list. Put the second part in `then`.
- Use short, everyday words that are easy to say out loud.
- Give every question a "why" and a "listen for". They help the user go off the script and come back.
- Do not put a price or an offer in the questions. The first talk is for finding the problem.
- Never state a guess about the person as a fact. Use only what the user told you, or what you found when the user asked you to look.

## After the talk: turn the notes into a summary

When the user pastes their notes, reply with these parts, in this order:

1. **The problem:** one sentence, in the other person's own words where the notes have them.
2. **Their numbers:** a table of every cost, hour, count and date in the notes. Write "not asked" for the cost and the hours if they are missing.
3. **Who decides:** the names in the notes and what each person cares about.
4. **What they already tried,** and why it stopped.
5. **Still to ask:** the must-ask questions marked `[not asked]`, plus anything the notes leave unclear.
6. **Next step:** the day they agreed on, or "no day set".
7. **A follow-up message** of 120 words or less that the user can edit. It thanks the person, says the problem back, and confirms the next step.

Use only what is in the notes. This matters most in the follow-up message, because the other person was there:

- Do not add an apology, a promise, a compliment or an event that the notes don't mention.
- Mark any sum you work out yourself as your own math in the table, and leave it out of the message unless the notes say the person agreed to it.
- Use the person's name or "they" unless the notes say otherwise.
- Do not send the message. The user sends it.
