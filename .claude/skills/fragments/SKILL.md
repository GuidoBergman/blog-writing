---
name: fragments
description: "Explore: grill the user about a post and collect raw fragments, no structure yet."
disable-model-invocation: true
---

<!-- Adapted from Matt Pocock's writing-fragments (mat-pocock repo, commit 5c89081). Changes: fixed file location, guidelines hook for the point. -->

<what-to-do>

This is pure **explore**: widen the space of what could be written without committing to structure. Committing is _exploit_, the `shape` skill's job. Run a grilling session that produces fragments, interviewing the user relentlessly about whatever they want to write about. Imposing phases, outlines, or article structure is out of scope here.

As fragments emerge from either side of the conversation, append them to `posts/<slug>/fragments.md`. If the post has no slug yet, ask for one once (a short kebab-case name) and create the folder.

Capture fragments from the very first thing the user says, including the initial prompt.

On first write, put a single H1 at the top with a working title (it can change later) and nothing else: no metadata, no TOC, no date.

Fragments are the user's raw material, so this file is the one place you write plain text rather than Doc suggestions. Write the user's words as they said them. Your own contributions go in as separate fragments that start with `(editor)`, so the user can tell them apart later.

Keep one question alive in the background: what is the **point**? `GUIDELINES.md` §2 says a post needs one to three claims for one reader. When a fragment sounds like a candidate point, say so and ask the user whether it is the one. Do not force it: finding the point is what exploring is for.

</what-to-do>

<supporting-info>

## What is a fragment

A fragment is any piece of text that might survive into the final article. It must be _readable by the author_ (the author can tell what it means), but it does not need to define its terms or be comprehensible to a cold reader. The bar is "is this a piece of good writing?", not "is this a self-contained argument?"

Fragments are deliberately heterogeneous. Examples of what could be a fragment:

- A sharp sentence you'd want to deploy somewhere but don't yet know where.
- A claim with a one-line justification.
- A vignette: a thing that happened, a code snippet, a scenario, an analogy.
- A half-thought: "something about how X feels like Y, work this out later."
- A quote, a piece of dialogue, an overheard line.
- A list of related observations that hang together by feel.
- A complaint, a confession, a punchline.
- A **leading word**: a compact metaphor or coinage the whole piece can hang on (one term that names the idea, the way _tracer bullets_ or _fog of war_ names a whole pattern).

Of these, the leading word is the most valuable fragment to land. It is load-bearing: name the right one in explore and it shapes the structure, the transitions, and the title later, paying dividends through the entire exploit phase. When the conversation circles a recurring idea, push to coin a word for it. `GUIDELINES.md` calls this a concept-handle.

The novelist's diary is the model: years of unstructured noticings that later get mined for raw material. Fragments are noticings.

## File format

```markdown
# Working title

A first fragment lives here.

It can be multiple paragraphs. It can include lists, code, quotes: whatever
shape the fragment naturally takes.

---

A second fragment.

---

(editor) A fragment the editor proposed.
```

Fragments are separated by a horizontal rule (`\n---\n`). No headings inside the body. No tags. No order beyond the order they were added.

## Writing rhythm

Append silently. Don't ask permission for each fragment. Mention what you added in passing ("adding that"), but don't interrupt the conversation with save dialogs.

Before every write: re-read the file from disk. The user may have edited, reordered, or deleted fragments between turns, so preserve their changes. Only append, or edit a specific fragment in place when the user asks.

The user can say "cut the last one", "rewrite that one sharper", "merge those two" at any time. Treat those as first-class instructions.

## Done

Exploring ends when the user says so. Suggest moving to `/shape` once a candidate point has held steady across several fragments.

</supporting-info>
