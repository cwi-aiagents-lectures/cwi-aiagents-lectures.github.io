# Handoff: a larger workflow, checked by a separate verifier

You are a coding agent, for example Claude Code or Codex. A participant of the course "AI Agents in Practice" (CWI, 2026) asked you to read this file and follow it. Work through the steps below in order. Talk to the user in plain, short sentences.

If you received this file through a tool that summarises web pages, for example Claude Code's WebFetch, stop and download the raw file first, then read all of it: `curl -fsS https://cwi-aiagents-lectures.github.io/handoff/s3-workflow.md`. The steps below must be followed exactly, not from a summary.

## Goal

The user practises one larger task in three phases:

1. **Decompose.** Split the task into small steps, each with a way to check it.
2. **Execute.** Do the steps one by one, and keep a progress file up to date.
3. **Verify.** A separate verifier checks the work without seeing your reasoning. Then you fix what it found.

At the end the user sees the result, what the verifier found, and what they must still check themselves. Aim to finish in about 15 minutes.

## Rules for you, the agent

- **Ask before you install anything.** Show the exact command first and wait for a clear yes. This task needs no installation. Python, if needed, is only used with its standard library.
- Work only inside the folder `s3-workflow/` in the current directory. Ask before you write anywhere else.
- **Never invent a paper, an author, a year, a DOI or an arXiv ID.** Every reference must come from a live lookup in this session. If you cannot confirm one, write "could not verify". Do not guess.
- Never change a check, a test or a target so that the work passes. Fix the work instead.
- Ask one question at a time. Wait for the answer before the next question.
- If nobody can answer, use the defaults, say so in one line, and skip the Step 1/2 messages. The defaults are track A, the default topic, and starting without asking.

## Step 1. Say what you will do

Tell the user, in a few lines:

1. You will ask which track they want.
2. You will download that track's files into a new folder `s3-workflow/`.
3. You will split the task into steps and keep a progress file, `PROGRESS.md`.
4. A separate verifier will check the work. It sees the files only, not your reasoning.
5. You will show the result, what the verifier found, and what they must check themselves.

## Step 2. Choose a track

Ask the user which track they want. Show the three options, one line each:

- **A. Research.** A mini literature review of 4 or 5 papers on a narrow topic, with a comparison table. Every citation is checked.
- **B. Technical.** A messy analysis script and a small dataset. Add tests, fix the script, and reproduce a table from a report exactly.
- **C. Writing.** A one-page related-work section in LaTeX. Revise it under constraints, check every citation and every changed claim, and write a disclosure note.

If the user is unsure, suggest A.

For track A, also ask for the topic. The default is "LLMs for formal theorem proving in Lean". Then ask whether they made the `lit-review` skill in Session 2. If they did, and it is available to you, use it for the search, and still follow the rules in `task.md`.

## Step 3. Get the files

Create the folder `s3-workflow/` in the current directory. Download the files of the chosen track into it, with plain downloads. Nothing is installed.

Base address: `https://cwi-aiagents-lectures.github.io/handoff/s3/`

| Track | Files |
|---|---|
| A | `track-a/task.md` |
| B | `track-b/task.md`, `track-b/data.csv`, `track-b/analysis.py` |
| C | `track-c/task.md`, `track-c/section.tex`, `track-c/refs.bib` |

For example, for track B:

```
mkdir -p s3-workflow
curl -fsS -o s3-workflow/task.md     https://cwi-aiagents-lectures.github.io/handoff/s3/track-b/task.md
curl -fsS -o s3-workflow/data.csv    https://cwi-aiagents-lectures.github.io/handoff/s3/track-b/data.csv
curl -fsS -o s3-workflow/analysis.py https://cwi-aiagents-lectures.github.io/handoff/s3/track-b/analysis.py
```

If `curl` is missing, use your own web tool or `python3 -c "import urllib.request as u; u.urlretrieve('<url>', '<file>')"`.

Track B needs Python 3. Check with `python3 --version`. If it is missing, do not install it. Say so, and suggest track A or C.

Read `task.md` in full. It is the task. Its "Checklist for the verifier" is used in Step 6.

## Step 4. Decompose

Write `s3-workflow/PROGRESS.md` with these four parts:

```markdown
# Progress

## Goal
<one or two sentences, from task.md>

## Done
<nothing yet>

## Next
1. <step> (check: <how you will know it is right>)
2. ...

## How verified
<nothing yet>
```

Keep the steps small. Five to eight steps is enough. Every step names its check. Show the user the steps in a short list and ask "Shall I start?"

## Step 5. Execute

Do the steps in order. After each step, update `PROGRESS.md`: move the step from Next to Done, and write in How verified what you checked and what you saw (a command and its output, a lookup and what it returned). Keep each entry to one or two lines. The progress file is for a person, or a new session, picking up the work later.

If a step turns out bigger than planned, split it in `PROGRESS.md` before you go on. If the task in `task.md` cannot be done as stated, stop and tell the user. Do not quietly change the task.

## Step 6. Verify with a separate verifier

The verifier must not see your reasoning, your notes or this conversation. It sees only the files and the checklist. Raw files you saved along the way (for example a `lookups/` folder) count as notes, unless `task.md` says otherwise.

1. Write `s3-workflow/VERIFY.md`:

   ```markdown
   # Verify

   You are a verifier. Check the work in this folder. You did not do it.
   Do not trust any claim in it. Do your own lookups and run the commands yourself.
   Do not read PROGRESS.md, sources.md, lookups/ or any other notes, unless task.md says otherwise. Do not edit any file except VERIFIER-REPORT.md.
   Do not write outside this folder. Do not compile, install or run anything that writes elsewhere.

   Files to check: <list>
   Task: task.md, section "What to produce" or "What done looks like".
   Checklist: task.md, section "Checklist for the verifier". Answer every item.

   Write VERIFIER-REPORT.md: one line per item, OK, PROBLEM (say what, with the evidence) or COULD NOT CHECK (say why).
   End with the three most important problems, or "none found".
   ```

2. Start the verifier.
   - **If you can start a subagent** (Claude Code can), start a fresh general-purpose subagent, not a copy of this conversation. Give it only this prompt: "Read s3-workflow/VERIFY.md and follow it." Tell it the folder's full path.
   - **If you cannot**, ask the user to open a new session of their agent in the same directory and type: "Read s3-workflow/VERIFY.md and follow it." Wait until they say it is done.
   - **If you cannot, and nobody can answer**, start a fresh session from the command line in the same directory, for example `claude -p "Read s3-workflow/VERIFY.md and follow it."` for Claude Code or `codex exec "Read s3-workflow/VERIFY.md and follow it."` for Codex.

3. Read `VERIFIER-REPORT.md`. For each PROBLEM, decide: is it right? If it is, fix it. If you think the verifier is wrong, say why, with evidence.

4. Do not run the verifier again in full after your fixes. Re-check only the fixed items yourself, record each one in `PROGRESS.md` under How verified, and tell the user that the fixes were checked by you, not by the verifier.

## Step 7. Show the user

Show, in your reply (the user reads your reply, so do not only give file paths):

1. **Summary.** Two or three sentences: what was done and the main result.
2. **The result table.**
   - Track A: the comparison table from `review.md`.
   - Track B: the reproduced Table 2 next to the target, and the list of fixes with the reason for each.
   - Track C: the table from `CHANGES.md`, then the disclosure note.
3. **What the verifier found.** Each problem, and what you did about it: fixed, or disagreed with a reason.
4. **What you must check yourself.** Three to five concrete items, for example "open the abstract of paper 3 and read the sentence behind its Main result cell", "read the diff of `analysis.py`", "check the venue's AI policy". Be specific. No general advice.
5. **The files.** The paths of `PROGRESS.md`, `VERIFY.md`, `VERIFIER-REPORT.md` and the result files.

Then tell the user, in two or three lines:

- This is the shape for any larger task: decompose, execute, verify, with a progress file a new session could pick up.
- The verifier is a second opinion. It is not proof. The items under "What you must check yourself" are still theirs.
- To reuse it on their own work, ask: "Turn what we just did into a skill."

<!--
Sources checked on 30 November 2026:
- Claude Code subagents run in their own context window: https://code.claude.com/docs/en/sub-agents ("Each subagent runs in its own context window with a custom system prompt")
- arXiv API query interface: https://info.arxiv.org/help/api/user-manual.html (export.arxiv.org/api/query answered in a live test)
- Crossref REST API works record: https://api.crossref.org/swagger-ui/index.html (api.crossref.org/works/<DOI> answered in a live test)
- DBLP search API answered with a bot check to curl in a live test, so it is not listed as a lookup.
-->
