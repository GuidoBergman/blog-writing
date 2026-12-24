# Writing guidelines

The advice the editor applies, distilled from the articles in `sources/`. Every rule carries at least one verbatim quote and the slug of its source file. `sources/SOURCES.tsv` maps each slug to its URL. A line marked **(judgement)** is synthesis that no single source states. Present it as the editor's own view, never as the authors'.

Run `scripts/check_quotes.py` after editing this file. It fails on any quote that is not word for word in its source.

## 1. Process: loose, then tight

**Draft to find out what you think, then rewrite for the reader.** Ideas arrive while writing, so a full plan up front is impossible. A thinking draft is shaped for the writer, though, and gets in the reader's way until it is rewritten.

> "My strategy is loose, then tight. I write the first draft of an essay fast, trying out all kinds of ideas. Then I spend days rewriting it very carefully."
> — `pg-how-to-write-usefully`

> "expect 80% of the ideas in an essay to happen after you start writing it, and 50% of those you start with to be wrong"
> — `pg-writing-briefly`

> "just start rambling onto the page, and make any corrections/edits that my current state of knowledge already forces."
> — `karnofsky-learning-by-writing`

> "You have used your text as you must use it to help yourself think, but you're going to use writing patterns and language patterns that interfere with the way your readers read"
> — `mcenerney-craft-of-writing-transcript`

**Revise the summary and outline on every pass.** Each pass re-checks the claim before the prose grows around it.

> "**Write iteratively**: Write abstract → bullet point outline → introduction → first full draft → repeat"
> — `nanda-how-to-write-ml-papers`

## 2. The point: one claim, one reader

**Pin the point in one or two sentences, as a claim, for one named reader.** If the writer cannot state it, the structure problem is really a point problem. Go back to exploring.

> "At its core, a paper should present a narrative of one to three specific concrete claims that you believe to be true, that build to some useful takeaway(s). Everything else in the paper exists to support this narrative."
> — `nanda-how-to-write-ml-papers`

> "You actually just need to know 1-2 interesting things that the reader doesn't."
> — `evans-some-blogging-myths`

> "pick one person and write for them"
> — `evans-some-blogging-myths`

**To find the point in a pile, ask what you would show someone first.**

> "Which of these results would be most exciting to show someone?"
> — `nanda-how-to-write-ml-papers`

**Value to the reader beats clarity.** A clear section the reader does not need is still a cut.

> "If it's clear and useless, it's useless."
> — `mcenerney-craft-of-writing-transcript`

> "Nobody cares what ideas you have."
> — `mcenerney-craft-of-writing-transcript`

## 3. Relevance: the cut test

**The cut test: for every section, paragraph and example, ask what goes wrong if it is cut.** No good answer means cut.

> "A good outline is tight and minimal—every part of it should have a clear role in the overall narrative. If you don't have a good answer to "what goes wrong if I cut this", you should cut it."
> — `nanda-how-to-write-ml-papers`

**Interesting is not enough.** Material that is good but off-point goes to the post's `parked.md`, not the bin.

> "sometimes you've just got to leave out an observation which would be interesting and helpful but not at that particular part of your argument."
> — `alexander-nonfiction-writing-advice`

> "I'll share a couple of interesting things and then leave anything extra for another post."
> — `evans-some-blogging-myths`

> "I often see people get tripped up by wanting to include EVERYTHING in their blog post and then never publishing anything"
> — `evans-some-blogging-myths`

**A second idea is a second post.**

> "In retrospect, I think many of my early posts would've been better off as separate posts."
> — `luu-writing-non-advice`

## 4. Structure

**Answer first, then the reasons.** Each point raises the question the next part answers.

> "The clearest sequence is always to give the summarizing idea before you give the individual ideas being summarized."
> — `larson-pyramid-principle`

> "Any point you make must raise a question in the reader's mind, which you must answer horizontally on the line below."
> — `larson-pyramid-principle`

> "Structure your outline so that your document introduces information when it's most relevant to your reader."
> — `google-organizing-large-documents`

**Concepts before the parts that lean on them.** A section that needs an idea the reader has not met yet loses them. Either ground the idea earlier or move the section. **(judgement)** This rests on the grounding rule of the `shape` skill, not on a source here.

**Reverse outline a messy draft.** Reduce each paragraph to one line, check every line against the point, then merge, cut and reorder.

> "The first and last sentences of each body paragraph."
> — `miami-reverse-outlining`

> "Is each body paragraph sentence introducing a new concept or idea?"
> — `miami-reverse-outlining`

> "cut and fill to emphasize the central thread, like an illustrator inking over a pencil drawing."
> — `pg-age-of-the-essay`

**One claim, several independent arguments: put the strongest argument first.** State the claim and preview the arguments. Give each argument its own section with a heading that states it, and put dependencies before what depends on them. **(judgement)** Readers drop off, so the best case should reach them all. Lead instead with what the reader already accepts only when the audience is hostile.

**Exploratory essays are the exception.** They follow a question rather than defend an answer, but still cut toward one thread.

> "An essay doesn't begin with a statement, but with a question."
> — `pg-age-of-the-essay`

> "Of all the places to go next, choose the most interesting."
> — `pg-age-of-the-essay`

**Give each paragraph one job, stated in its first and last sentence.**

> "I recommend first planning out clear opening and closing sentences of each paragraph: what does the paragraph show and how does it fit into the paper?"
> — `nanda-how-to-write-ml-papers`

> "Defend your flow of ideas at all costs."
> — `alexander-nonfiction-writing-advice`

## 5. Expand or compress

**Expand where a skeptical reader would doubt or get lost.** Compress how you got there and background the reader already has.

> "The north star is to convince a skeptical, engaged reader that your claims are true"
> — `nanda-how-to-write-ml-papers`

**Concrete example first, then the general point.**

> "If you're going to be making a complicated point, start with a concrete example."
> — `alexander-nonfiction-writing-advice`

> "Leaving out examples makes it harder for the reader to relate the new terminology to their own experiences."
> — `evans-confusing-explanations`

**Few new concepts at a time.** See pattern 8, "introducing too many concepts at a time", and pattern 9, "starting out abstract", in `evans-confusing-explanations`.

**State the limits and what the post is not covering, briefly and early.**

> "I generally have a much higher opinion of a piece of work if it clearly acknowledges its limitations up front."
> — `nanda-how-to-write-ml-papers`

> "Listing the things I'm not doing is also helpful to readers"
> — `evans-tactics-for-writing-in-public`

## 6. Persuasion and honesty

**Raise the strongest objection yourself.**

> "you sound a lot more credible, and your opponents a lot less persuasive, if you're the one who brings the possible counterarguments up yourself."
> — `alexander-nonfiction-writing-advice`

**Claims as strong as the evidence allows, no stronger. Hedge in plain words.**

> "Useful writing makes claims that are as strong as they can be made without becoming false."
> — `pg-how-to-write-usefully`

> "My main strategy here is to just add qualifiers like "My understanding is.." or "I think.." before statements that I'm not totally sure of."
> — `evans-some-blogging-myths`

**Name the key idea** so readers keep it.

> "Give it a nice concept-handle so that they'll remember it and be able to use it to solve other problems!"
> — `alexander-nonfiction-writing-advice`

## 7. Shipping

**Get one reader to mark what confuses or drags.**

> "have friends you trust read your stuff and tell you which bits are confusing or drag"
> — `pg-writing-briefly`

**Publish when you can't find more problems yourself. Originality is not the bar.**

> "I can't easily find more problems with this, so it's time to see whether others can"
> — `karnofsky-learning-by-writing`

> "This is a mental trap that does nothing but hold you back."
> — `willison-what-to-blog-about`
