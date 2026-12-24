---
name: review
description: "Review a post draft against GUIDELINES.md: reverse outline, cut test, then suggestions in its Claude Doc."
disable-model-invocation: true
---

Review the post's Claude Doc as an editor. Every change goes in as a Doc suggestion or comment for the user to accept or reject. Read `GUIDELINES.md`, `docs/interface.md` and `posts/<slug>/decisions.md` before starting, then read the Doc in full. If the post has no Doc yet, ask the user to paste the draft or point to a file, and create the Doc from it first.

Work **top-down**: structure before sentences. A sentence edit on a paragraph that gets cut is wasted work for the user.

## 1. Find the point

State in one or two sentences the point the draft actually makes, as a cold reader would take it. Compare it with the point recorded in `decisions.md`.

- They match: go on.
- They differ, or the draft has no single point: this is the main finding of the review. Put 2–4 candidate points drawn from the draft on the options page, and stop after step 2. Lower-level suggestions wait until the point is settled.

## 2. Reverse outline

Write `posts/<slug>/outline.md`: one numbered line per paragraph, saying what it does. Then tag each line with three things:

- which claim or argument it serves
- the **cut test** (`GUIDELINES.md` §3): `keep` with what breaks without it, `cut`, `park` (good but off-point), or `merge with N`
- which concepts it needs that are not yet grounded by an earlier line

Done when every paragraph has a line and every line has all three tags.

## 3. Structural suggestions

From the outline, suggest in this order of priority:

1. Cuts, parks and merges.
2. Moves: answer first, strongest argument first, and grounding before use (§4).
3. Gaps: a claim with no example, an objection never raised, a missing limit (§5, §6).

Put each as a comment anchored on the passage it concerns. Use a deletion suggestion only for a clear cut. Moves stay as comments, because a move rewritten as a deletion plus an insertion is hard to review.

## 4. Local suggestions

Only on paragraphs the outline keeps: substitutions for unclear or weak sentences, hedges that are missing or excessive (§6), and paragraph first and last sentences that don't state the paragraph's job (§4). Keep the user's voice. Suggest the smallest change that fixes the problem.

## Every suggestion

- Cites the guideline it rests on by section, and quotes it when the reason is not obvious: "§3 cut test: nothing in the argument depends on this."
- Says when it is your own view rather than the guidelines'.
- Earns its place. Give the user the ten suggestions that matter most in this pass, not every one you can find. Note in your summary what you held back.

## Finish

Give the user the Doc link and a summary in chat: how many suggestions, the main finding, and what the next pass should look at. When the user sends a comment to Claude, answer it in its thread. Where a structural finding is a real choice (two orders, two cuts), put it on the options page rather than in a comment. Record every decision the user makes in `decisions.md`.
