# How the user reviews: a Claude Doc for the draft, an options page for choices

The user reviews in two places on claude.ai. Both reach this session: a comment the user **sends to Claude** arrives as a message naming the artifact and the thread. A plain comment does not.

## The draft: one Claude Doc per post

The draft lives in a Claude Doc while it is being written. The editor's changes go in as the Doc's native **suggestions**, which the user accepts or rejects in the text, and its notes go in as comments.

- **Create it** the first time a post needs a draft: `create_from_type` (claude-artifacts) with the Docs type slug `c8f0b311-af6a-4d22-a07b-61eb818fc35d` and the post's working title. Follow the instructions the create result carries. Write the Doc's URL and id into `posts/<slug>/decisions.md` under `Doc:`.
- **Before the first edit of a session**, read the Docs connector's guide topics `topic.index`, `topic.suggestions` and `topic.comments`. They own the syntax for suggestions, comments and replies, so follow them rather than anything remembered.
- **Every change to the user's words is a suggestion**, never a plain edit. Comments carry the reasons: the guideline section, and a quote when the reason is not obvious.
- **When the user sends a comment to Claude**, answer it in its thread. Change the text only through a new suggestion, unless the comment asks for a direct edit.
- **Snapshot to git.** Before each commit, and whenever the user asks, export the Doc to Markdown with the Docs connector's export and save it as `posts/<slug>/draft.md`. The Doc is the source of truth, and `draft.md` is its last snapshot. Never edit `draft.md` by hand.

## Choices between options: the options page

Use the options page only when the user must pick between alternatives, such as candidate points, openings, section orders or two framings. A single suggestion goes in the Doc instead.

1. Copy `templates/options.html` to `posts/<slug>/options.html`. Replace the JSON inside `<script type="application/json" id="data">` with this round's questions, following the sample's shape. Increase `round` each time. Each question gets 2–4 options, one `recommended`, and for each option its `text` (the actual wording or plan), `why` (the guideline section, or "(judgement)") and `tradeoff`. Write every `<` inside the JSON as `\u003c`.
2. Publish it with `publish_files`. Each post has **one** options page, reused for every round:
   - First round: publish without a slug, then `declare_capabilities` with `{"comments": {}}` (the Send button needs it). Record the page's slug and URL in `decisions.md` under `Options page:`.
   - Later rounds: republish to that slug with `base_version` from `get_artifact`. The declaration carries over.
3. Give the user the link. Every key acts at once, with no confirm step: `1`–`9` pick an option, `a` picks the recommendation, `←`/`→` select the previous or next option, `↑`/`↓` (or `k`/`j`) move between questions, `n` opens the note, and `s` sends. That posts their choices as a comment sent to Claude, which wakes this session.
4. Read the choices from the message (or from `read_comments`), reply in the thread with one line confirming what you will do, record each pick and note in `decisions.md`, then carry them out.

If sending fails, the page copies the choices to the clipboard and the user pastes them in the terminal. Treat that paste the same way.
