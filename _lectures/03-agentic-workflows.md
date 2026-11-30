---
number: 3
title: Building Effective Agentic Workflows
subtitle: Larger and longer work with agents, and verifying results instead of trusting them.
date: 2026-12-01 10:30:00 +0100
room: Euler room
track: Practical
description: >-
  Decomposing larger tasks, keeping long work coherent, failure modes and
  verification, and agents in research and technical work with integrity.
topics:
  - Decomposition
  - Long interactions
  - Verification
  - Research workflows
  - Academic integrity
interactive: A larger workflow on a research, technical or writing track, with a progress file, a fresh verifier and your own final check.
readings:
  core:
    - authors: Liu et al.
      title: "Lost in the Middle: How Language Models Use Long Contexts"
      url: https://arxiv.org/abs/2307.03172
      year: 2023
    - authors: Becker et al. (METR)
      title: Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity
      url: https://arxiv.org/abs/2507.09089
      year: 2025
  optional:
    - authors: Dell'Acqua et al.
      title: Navigating the Jagged Technological Frontier
      url: https://doi.org/10.2139/ssrn.4573321
      year: 2023
      note: Harvard Business School Working Paper 24-013.
    - authors: Anthropic
      title: How We Built Our Multi-Agent Research System
      url: https://www.anthropic.com/research/multi-agent-research-system
      year: 2025
    - authors: Cognition
      title: Don't Build Multi-Agents
      url: https://cognition.com/blog/dont-build-multi-agents
      year: 2025
    - authors: Chroma
      title: "Context Rot: How Increasing Input Tokens Impacts LLM Performance"
      url: https://www.trychroma.com/research/context-rot
      year: 2025
    - authors: Asai et al.
      title: "OpenScholar: Synthesizing Scientific Literature with Retrieval-Augmented LMs"
      url: https://arxiv.org/abs/2411.14199
      year: 2024
materials: []
---

## Overview

This session moves from single tasks to agentic *workflows*: larger research
and technical work that spans many steps, sessions, or agents. The emphasis is
on keeping long work coherent and on verifying results rather than trusting
them. By the end, you should have the practical foundation to use agents
independently and effectively.

## Learning outcomes

After this session you can:

- decompose a larger task and decide which parts to delegate and which to keep.
- choose between a single agent, subagents, and parallel sessions.
- keep long work coherent with a context budget, compaction, progress files,
  and handoffs.
- recognise common failure modes and apply verification strategies.
- use agents in literature work and writing while meeting integrity
  requirements.

## What we will cover

- **Your stories.** Two or three participants share what they asked an agent
  since Session 2, what happened, and what they checked.
- **Decomposition.** Split big work until each piece has a check, with one
  related-work section as the running example. Five workflow shapes, a chain,
  a router, splitting or voting, a lead with workers, and a writer with a
  critic. When many agents pay off, and what they cost in tokens. Many
  readers, one writer. What subagents are for now, parallel sessions in git
  worktrees, and what you keep for yourself.
- **Long interactions.** A million-token window rarely runs out, and you still
  pay for all of it. Why more text makes the same question harder. Compaction,
  and when to compact, clear, or hand off. A progress file for research work,
  and picking the work up the next day.
- **Verification and failure modes.** Invented references, tests edited to
  pass, quiet changes of scope, "done" when it is not done, and agreeing when
  you push back. Checking the work in a fresh session, reading the diff, and
  rerunning results from a script. Developers who felt faster and were slower
  ([Becker et al., 2025](https://arxiv.org/abs/2507.09089)), and a five-task
  personal evaluation built from your own work.
- **Agents in research, and integrity.** Deep-research tools and what they get
  wrong. Checking every reference twice, for whether it exists and whether it
  says what you cite it for.
  Writing support, disclosure rules of venues and funders, and why peer review
  stays out of chatbots. Scripts you can rerun for technical work, and a
  checklist before you submit.

## Interactive component

A larger hands-on workflow. Your agent reads a course handoff file and asks
you to pick a track. It splits the task into steps that each have a check,
keeps a `PROGRESS.md`, and then starts a fresh verifier that sees only the
files. You finish by checking two of the items it lists for you.

- **Research track.** A mini review of four or five papers on a narrow topic,
  with a comparison table. Every citation is checked.
- **Technical track.** A messy analysis script and a small dataset. Add tests,
  fix the script, and reproduce a table from a report exactly.
- **Writing track.** A one-page related-work section in LaTeX. Revise it under
  constraints, check every citation and every changed claim, and write a short
  disclosure note.
