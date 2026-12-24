---
name: shape
description: "Exploit: shape a post's raw material into a draft, block by block, offering options grounded in GUIDELINES.md."
disable-model-invocation: true
---

<!-- Adapted from Matt Pocock's writing-shape (mat-pocock repo, commit 5c89081). Changes: fixed file locations, a pinned point before openings, options cite GUIDELINES.md, blocks land as Claude Doc suggestions, choices go on the options page, leftovers parked. -->

<what-to-do>

The input pile is `posts/<slug>/fragments.md`, or a messy draft the user wants restructured. Read it end-to-end before doing anything else. Also read `GUIDELINES.md` and `posts/<slug>/decisions.md` if it exists.

This is **exploit**: the exploring is done and the pile is fixed. Commit to a structure and mine the pile to fill it. The pile is read-only to this skill.

The output is the post's Claude Doc. Every block you add goes in as a Doc **suggestion**, never as plain text, so the user accepts, edits or rejects it. Every choice between alternatives goes on the post's options page. `docs/interface.md` covers both.

</what-to-do>

<supporting-info>

## The loop

1. **Read the pile.** Read the input file in full. Form a sense of what's in it.
2. **Pin the point.** Propose the post's point as one or two sentences: a claim, for one named reader (`GUIDELINES.md` §2). Put 2–4 versions on the options page if the pile supports several. The user picks or adds a note with a rewrite. Record it at the top of `decisions.md`. If no candidate holds up, say so and send the user back to `/fragments`. A structure cannot be built around a missing point.
3. **Establish the prerequisites.** Settle with the user what the reader knows walking in: the concepts that are **grounded** from the start. Everything else must be grounded by a block before a later block can lean on it. See [Grounding](#grounding).
4. **Draft 2–3 candidate openings.** Each implies a different angle on the pinned point. Put them on the options page, each with the guideline it follows and what it trades away. The user picks one, or describes a hybrid in the note. The chosen opening defines what the rest of the article must do.
5. **Propose the spine.** List the sections as one-line claims in order, before writing any of them. For one claim backed by several arguments, follow `GUIDELINES.md` §4. Each section line names what it grounds and passes the cut test. Agree the spine with the user and record it in `decisions.md`.
6. **Grow block by block.** Ask "given what's on the page, what does the reader need to hear next?" Pull material from the pile to answer. When there is a real choice (two examples, two framings, prose vs table), put 2–4 options on the options page with the trade-off and a recommendation. Batch several open choices into one round where they don't depend on each other. When there is no real choice, propose one in chat. The next block may only lean on grounded concepts, and grounds new ones as it lands.
7. **Insert each agreed block as a suggestion** in the Doc, creating the Doc first if the post has none, then tell the user it is ready to review.
8. **Loop steps 6–7 until the spine is filled.** The user decides when it's done.

Record every choice the user makes between options in `decisions.md`: one line saying what was chosen and why. Later sessions read it instead of re-asking.

## Grounding

Every **concept** has to be **grounded** before a block can lean on it: the reader either walked in knowing it or met it in an earlier block. A block that reaches for an ungrounded concept loses the reader. The unit is the concept, not the word for it: a block can lean on an idea the reader lacks even with no jargon in sight. Where a concept has a name (a **term**), grounding it means landing the idea and the term together.

A concept gets grounded one of two ways:

- **Prerequisite**: grounded before the opening. The reader brings it. Fixed at the start.
- **Introduced**: a block establishes it, and from then on it's grounded for the rest of the article.

Keep a running list of what's grounded, in `decisions.md`. When you ask "what does the reader need to hear next?", an ungrounded concept the next move needs is itself the answer: ground it first or you can't make the move.

The lever is what you make a prerequisite versus what you ground inside the article. Demand too much up front and you shut readers out; ground too much inside and the opening drowns in definitions. Settle it with the user when you establish prerequisites.

## Conversational feel

This is a grilling session inverted. In exploring, the question was "what are you actually noticing?" Here it's "what is this article actually arguing, and in what order does the reader need to hear it?" Push back. Refuse to let weak transitions slide. If a block doesn't earn its place, say so.

Moves to keep using, each tied to `GUIDELINES.md`:

- "If I cut this, what breaks?" (§3, the cut test)
- "What does this paragraph do for the reader that the previous one didn't?" (§4)
- "The opening promised X. We've drifted to Y. Either re-thread it or change the opening." (§4)
- "Where's the concrete example?" (§5)
- "Which objection will the skeptical reader raise here?" (§6)
- "Is this prose, or should it be a list? Why prose?"
- "This sentence is doing two jobs: split it or pick one."

Cite the guideline when you lean on it, briefly: "§3 cut test: nothing breaks without this, so I'd park it." When the advice is your own view rather than the guidelines', say so.

## Pulling from the pile

Treat the raw material as a quarry, not a script. Pull a fragment, rework it to fit the surrounding paragraph, and place it. Keep the user's own wording wherever it works: the post should sound like them.

If the pile lacks something the article needs, name the gap explicitly: "We need an example here and the pile doesn't have one. Give me one now or we cut this section."

Fragments that are good but off-point go to `posts/<slug>/parked.md` with one line on why, per `GUIDELINES.md` §3. Parking is not deleting: the user may want them for another post.

## Format arguments to actually have

When choosing how to render a block, weigh these trade-offs out loud with the user, not silently:

- **Prose vs. list.** Prose carries argument; lists carry parallel items. If items aren't truly parallel, prose is better. If they are, a list is faster to scan.
- **Inline vs. callout.** Tips, warnings, and asides go in callouts, but only if they'd genuinely derail the main argument inline.
- **Table vs. repeated structure.** If the same shape repeats 3+ times with the same fields, a table. Otherwise prose with bold leads.
- **Quote vs. paraphrase.** Quote when the original wording is the point. Paraphrase when only the idea matters.
- **Code block vs. inline code.** Multi-line, runnable, or illustrative → block. Single token or identifier → inline.

## Writing rhythm

Re-read the Doc before every write: the user edits it between turns. Append new suggestions after the last accepted text. Text the user has accepted is theirs: change it only through a new suggestion. If the user asks for a block to be redone, put the new version in as a substitution suggestion and leave the rest alone.

## Out of scope

- Mining for new fragments that aren't in the pile (handle gaps as in "Pulling from the pile").
- Editing the pile.
- Line-editing finished sections, which is `/review`'s job.
- Publishing, formatting for a specific platform, or adding frontmatter the user didn't ask for.

</supporting-info>
