# Track C. Revise a related-work section and check every citation

This is an exercise for the course "AI Agents in Practice" (CWI, 2026). The text of the section is invented. The papers in `refs.bib` are real.

## The situation

A co-author drafted the related-work section of a short paper, in `section.tex`, with the references in `refs.bib`. The paper is due soon. Check the section as you would check a co-author's draft before submission, and revise it.

## Files

- `section.tex`. The section, as a small LaTeX document. Compiling it is optional and needs a LaTeX installation.
- `refs.bib`. The references.
- `task.md`. This file.

## Constraints for the revision

1. Keep the length. The revised section has within 10% of the original word count (count the words of the text between `\section` and `\bibliographystyle`, for example with `wc -w`).
2. Keep the author's claims and wording, unless a claim is wrong or not supported by the cited paper. Do not polish the style for its own sake.
3. No new citation without a live lookup in this session (for example the arXiv API, Crossref or Semantic Scholar). Never write a reference from memory.
4. Every changed claim is checked against the cited paper. The abstract is the minimum. Say what you checked it against.
5. Fix wrong bibliography fields against the paper's own record (the DOI record, the venue's page or arXiv).

## What to produce

- `section-revised.tex` and `refs-revised.bib`. Keep the originals unchanged.
- `CHANGES.md`. A table with one row per change: the old text, the new text, the reason, and the source you checked (with its link).
- `DISCLOSURE.md`. A DRAFT disclosure note of two or three sentences that the author could adapt for the paper. It says which tool was used and for what. It must not claim that the author has already checked the result. End it with a line for the author to fill in after checking, for example "[Author: confirm after checking every change and citation.]". Below the note, add one line reminding the author to check the venue's own policy on AI use.

## Useful lookups (free, no key needed)

- arXiv search: `https://export.arxiv.org/api/query?search_query=all:<word1>+AND+all:<word2>&max_results=10`. Join words with `+AND+`.
- arXiv record by ID: `https://export.arxiv.org/api/query?id_list=<arXiv ID>`
- Crossref search: `https://api.crossref.org/works?query.bibliographic=<words>&rows=5`
- Crossref record: `https://api.crossref.org/works/<DOI>`
- Semantic Scholar search: `https://api.semanticscholar.org/graph/v1/paper/search?query=<words>&fields=title,authors,year,venue,externalIds,abstract&limit=5`. Without a key it often answers "Too Many Requests". Wait a few seconds and try once more, or use another source.

## Checklist for the verifier

The verifier reads only the files, never the writer's notes. For each item, answer OK, PROBLEM (say what) or COULD NOT CHECK.

1. For every entry in `refs-revised.bib`, look up the paper's own record live. Do the title, the authors in their order, the year and the venue match?
2. For every sentence in `section-revised.tex` that carries a citation, does the cited paper support the sentence? Check against the abstract at least, fetched live.
3. For every row in `CHANGES.md`, was the change needed, and is the new text correct? Was a correct claim of the author changed or dropped?
4. Compare `section.tex` with `section-revised.tex` (`diff -u`). Is every change listed in `CHANGES.md`? Is the word count within 10%?
5. Is `DISCLOSURE.md` a draft of two or three sentences that describes what was done, without overclaiming, and without claiming that the author already checked the result?
6. Anything else that looks wrong, risky or unexplained.
