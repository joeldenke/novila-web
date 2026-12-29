---
name: pool-request
description: "Get a pull request in Novila's website checked by Auriga's pool and merged. Use when a change is ready or got new commits, or the owner says \"verifiera\" or asks for a merge."
---

# Get a pull request checked and merged

Auriga's pool is another session that checks the pull request, merged with the latest `main`, by the steps in
`.auriga/verify.json`, gives it a security review, and puts a receipt in its text. A merge can publish novila.app to
everyone at once, so the owner says yes to each merge.

1. `python3 tools/site/build_site.py`, push, and open a pull request to `main` if there is none. Leave the whole check to the pool.
2. Look for the pool: `send_message` with exactly `session_name` `Auriga supervisor` and `message` `?`, no `session_id`.
   It sends nothing and lists the sessions with that title.
   - **There is one:** `send_message` with `session_name` `Auriga supervisor`, its `session_id`, and exactly
     `auriga-verify request repo=joeldenke/novila-web pr=<n>`. End the turn; the answer wakes you. Never poll.
   - **There is none:** check it here. Clone Auriga beside this repository (`add_repo` for `joeldenke/auriga`, on its
     latest `main`), and in it run `python3 pool/check.py run --repo joeldenke/novila-web --pr <n>` in the background with
     `timeout: 7200000`. It refuses pull requests from other people's copies (forks): never check one in another way. Does it
     say `review=needed`: *Review* in Auriga's skill `verifier`. Tell the owner that no other session checked it. Never
     start a pool yourself. Can Auriga not be reached: say so, and wait.
3. The answer:
   - `verdict=pass` with `merged=owner`, or your own check's `verdict=pass`: step 4. This is the usual one.
   - `pass` with `merged=no`: `python3 pool/check.py holds --repo joeldenke/novila-web --pr <n>` says why. Ask again, and never merge past it.
   - `fail`: fix what the receipt shows, push, ask again. `conflict`: merge `origin/main` into the branch, push, ask again.
   - `error`: it could not run. Read why by running it here.
4. First run `python3 pool/check.py holds --repo joeldenke/novila-web --pr <n>` in Auriga's clone and keep its `review=`: the yes is for
   exactly the review that is there now. Tell the owner in plain words what visitors will notice and what a review found, and ask. After their own clear yes
   to this pull request, in the chat or in Auriga, run in Auriga's clone:
   `python3 pool/check.py merge --repo joeldenke/novila-web --pr <n> --head <the whole commit they said yes to> --owner-said-yes <that `review=`, never one fetched after the yes>`
   - `merge=moved`: `main` has moved. Ask for a new check, then the same command.
   - `merge=owner`: the review found something serious that the yes was not for. Tell them, and ask again.
   - `merge=refused`: the line above it says why. `merge=later`: GitHub or the network failed; run the same command again.

The script works in a clone named `novila-web` beside Auriga's.

A yes holds for that commit only, never for commits added later. Never merge any other way.
