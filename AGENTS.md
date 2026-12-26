# novila.app – instructions for every agent

What the site is, how it is built and what is copied from the app: `README.md`. Reviews follow `REVIEW.md`. Talk to the
owner in Swedish; code, docs, commits and PRs are in English. Never push to `main`: branch and PR, merged when the owner
asks. This repository is public.

- **Auriga** (the owner's overview of every agent; MCP connector `Auriga`, when the session has it): `report` when a
  task starts, changes course or ends, with the branch name as `task`; `ask_owner` when only the owner can decide,
  then `get_answer`. Without the connector, work as usual and ask in the chat.
