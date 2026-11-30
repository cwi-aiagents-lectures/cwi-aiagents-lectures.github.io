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
- Semantic Scholar search: `https://api.semanticscholar.org/graph/v1/paper/search?query=<words>&fields=title,authors,year,venue,externalIds,abstract&limit=10`. Without a key it often answers "Too Many Requests". Wait a few seconds and try once more, or use another source.

## What to produce

- `review.md` with:
  - two or three sentences on what the papers show together, and how they differ
  - a table with these columns: # | Paper (title, linked) | First author | Year | Where (venue or arXiv ID) | Approach | Evaluated on | Main result, as the abstract states it
  - a list of what could not be verified, and why, or "none".
- `sources.md`. For each paper, the link to its record and the sentence of the abstract that supports each claim in the table, copied verbatim.

## Checklist for the verifier

The verifier reads only `review.md` and this file, never the writer's notes or `sources.md`. It does its own lookups. For each paper, answer OK, PROBLEM (say what) or COULD NOT CHECK.

1. Does the paper exist? Fetch its record live by its ID or DOI. Do the title, the first author and the year match the table?
2. Does the paper say what the table claims? Fetch the abstract live. Check the Approach, Evaluated on and Main result cells against it. Numbers must match exactly, with their qualifiers (which benchmark, which model, which setting).
3. Is the link correct, and does it lead to this paper?
4. Does the summary at the top claim anything the table does not support?
5. Anything else that looks wrong, risky or unexplained.
