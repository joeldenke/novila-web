# novila.app – instructions for every agent

What the site is, how it is built and what is copied from the app: `README.md`. Reviews follow `REVIEW.md`. Talk to the
owner in Swedish; code, docs, commits and PRs are in English. Never push to `main`: branch and PR, merged when the owner
asks. This repository is public.

- **Checked and merged by Auriga's pool:** every PR is checked by the steps in `.auriga/verify.json` and gets a security review before
  it can be merged. Use skill `pool-request`; merge no other way, and only on the owner's yes: a merge publishes the site.
- **Auriga** (the owner's overview of every agent; MCP connector `Auriga`, when the session has it): `report` when a
  task starts, changes course or ends, with the branch name as `task`; `ask_owner` when only the owner can decide,
  then `get_answer`. Without the connector, work as usual and ask in the chat.
- **Who builds (owner's decision, automatic):** nobody asks for this and you don't ask either. Before writing code,
  decide which parts a test or check can judge, and hand each to the `builder` agent (`.claude/agents/builder.md`,
  Sonnet; `model: haiku` for mechanical parts). You plan, brief, read the diff, commit and ship as usual, in one branch
  and one PR.
  - Build yourself: what takes less to write than to brief, what is still being found out, what only the eye can judge,
    and risky parts: what `REVIEW.md` calls Important (policy, terms, health claims).
  - One builder at a time, or several when they share no files. A brief names the narrow check, such as `python3
    tools/site/build_site.py`.
  - `stuck` after its three tries: take over from the diff and its note, or correct a wrong brief once. Two stuck in
    one task: stop handing out and rethink the plan.
  - On a cheaper main model you build yourself, and hand what is stuck after three tries to `builder` with `model:
    opus`.
  - The PR says `Built by: <model> <n parts>, taken over: <n>`, so the owner sees whether it pays off.
