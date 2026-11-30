# Track A. A mini literature review with every citation checked

This is an exercise for the course "AI Agents in Practice" (CWI, 2026).

## The task

Write a mini literature review on a narrow topic: four or five papers, a comparison table, and a check of every citation. The default topic is "LLMs for formal theorem proving in Lean". The participant may choose their own narrow topic instead.

## Rules

- Every paper comes from a live lookup in this session. Never write a paper, author, year, venue, DOI or arXiv ID from memory.
- Every cell of the table that says what a paper does or finds must come from the paper's abstract (or its full text), fetched in this session.
- If a paper cannot be confirmed, write "could not verify" next to it. Do not guess.
- Prefer papers from the last three years, plus at most one older paper if it is central.

## Useful lookups (free, no key needed)

- arXiv search: `https://export.arxiv.org/api/query?search_query=all:<word1>+AND+all:<word2>&sortBy=relevance&max_results=20`. Join words with `+AND+`. A plain space between words gives an OR search with off-topic results.
- arXiv record by ID: `https://export.arxiv.org/api/query?id_list=<arXiv ID>`
- Crossref search: `https://api.crossref.org/works?query.bibliographic=<words>&rows=10`
- Crossref record: `https://api.crossref.org/works/<DOI>`
- Semantic Scholar search: `https://api.semanticscholar.org/graph/v1/paper/search?query=<words>&fields=title,authors,year,venue,externalIds,abstract&limit=10`. Without a key it often answers "Too Many Requests" (429). Wait a few seconds and try once more, or skip it.
- OpenReview API, for venue checks of papers reviewed on OpenReview: `https://api2.openreview.net/notes?id=<forum ID>`. Use the API only. OpenReview's web pages have a bot check. If the API also answers with a challenge (403), skip it and say so.

## What to produce

- `review.md` with:
  - two or three sentences on what the papers show together, and how they differ
  - a compact table with at most these six columns: # | Paper (title, linked) | First author | Year | Where (venue or arXiv ID) | One-line takeaway. Year is the year of the first arXiv version (or of publication, for papers not on arXiv). Keep each cell to about 15 words at most.
  - a list of what could not be verified, and why, or "none".
- `sources.md`. The details. For each paper, the link to its record, its approach, what it was evaluated on and its main result, each with the sentence of the abstract that supports it, copied verbatim.

## Checklist for the verifier

The verifier reads only `review.md` and this file, never the writer's notes or `sources.md`. It does its own lookups. For each paper, answer OK, PROBLEM (say what) or COULD NOT CHECK.

1. Does the paper exist? Fetch its record live by its ID or DOI. Do the title, the first author and the year match the table?
2. Does the paper say what the table claims? Fetch the abstract live. Check the One-line takeaway against it. Numbers must match exactly, with their qualifiers (which benchmark, which model, which setting).
3. Is the link correct, and does it lead to this paper?
4. Does the summary at the top claim anything the table does not support?
5. Anything else that looks wrong, risky or unexplained.
