---
number: 3
title: "Agentic Workflows, and Inside LLMs and Agents"
subtitle: Larger work with agents and checking it, then how LLMs and agents are trained and why that explains the way they behave.
date: 2026-12-01 10:30:00 +0100
room: Euler room
track: Technical
description: >-
  Part 1: splitting larger work into checkable pieces, long work, failure
  modes, checking, and research integrity. Part 2: how LLMs and agents are
  trained, what goes wrong when they are, and the main safety and security
  problems for agents.
topics:
  - Decomposition
  - Long work
  - Verification
  - Research integrity
  - How a model is made
  - Training agents
  - Safety and security
interactive: "Explain the behaviour: in pairs, trace real agent behaviours to their cause in training or the harness, and name a fix."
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
    - authors: Andrej Karpathy
      title: Deep Dive into LLMs like ChatGPT
      url: https://www.youtube.com/watch?v=7xTGNNLPyMI
      year: 2025
      note: Video.
    - authors: Ouyang et al.
      title: Training Language Models to Follow Instructions with Human Feedback
      url: https://arxiv.org/abs/2203.02155
      year: 2022
      note: The InstructGPT paper.
  optional:
    - authors: Justin Young (Anthropic)
      title: Effective Harnesses for Long-Running Agents
      url: https://www.anthropic.com/research/effective-harnesses-for-long-running-agents
      year: 2025
    - authors: Anthropic
      title: How We Built Our Multi-Agent Research System
      url: https://www.anthropic.com/research/multi-agent-research-system
      year: 2025
    - authors: Cognition
      title: Don't Build Multi-Agents
      url: https://cognition.com/blog/dont-build-multi-agents
      year: 2025
    - authors: Asai et al.
      title: "OpenScholar: Synthesizing Scientific Literature with Retrieval-Augmented LMs"
      url: https://arxiv.org/abs/2411.14199
      year: 2024
    - authors: Kalai et al.
      title: Why Language Models Hallucinate
      url: https://arxiv.org/abs/2509.04664
      year: 2025
    - authors: Bai et al.
      title: "Constitutional AI: Harmlessness from AI Feedback"
      url: https://arxiv.org/abs/2212.08073
      year: 2022
    - authors: Shao et al.
      title: "DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models"
      url: https://arxiv.org/abs/2402.03300
      year: 2024
      note: Introduces GRPO.
    - authors: DeepSeek-AI
      title: "DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning"
      url: https://arxiv.org/abs/2501.12948
      year: 2025
    - authors: Dell'Acqua et al.
      title: Navigating the Jagged Technological Frontier
      url: https://doi.org/10.2139/ssrn.4573321
      year: 2023
      note: Harvard Business School Working Paper 24-013.
    - authors: Lambert et al.
      title: "Tülu 3: Pushing Frontiers in Open Language Model Post-Training"
      url: https://arxiv.org/abs/2411.15124
      year: 2024
    - authors: Pan et al.
      title: Training Software Engineering Agents and Verifiers with SWE-Gym
      url: https://arxiv.org/abs/2412.21139
      year: 2024
    - authors: Amodei et al.
      title: Concrete Problems in AI Safety
      url: https://arxiv.org/abs/1606.06565
      year: 2016
    - authors: MacDiarmid et al.
      title: Natural Emergent Misalignment from Reward Hacking in Production RL
      url: https://arxiv.org/abs/2511.18397
      year: 2025
    - authors: Sharma et al.
      title: Towards Understanding Sycophancy in Language Models
      url: https://arxiv.org/abs/2310.13548
      year: 2023
    - authors: Greenblatt et al.
      title: Alignment Faking in Large Language Models
      url: https://arxiv.org/abs/2412.14093
      year: 2024
    - authors: Debenedetti et al.
      title: "AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents"
      url: https://arxiv.org/abs/2406.13352
      year: 2024
    - authors: Carlini et al.
      title: Extracting Training Data from Large Language Models
      url: https://arxiv.org/abs/2012.07805
      year: 2020
    - authors: Baker et al.
      title: Monitoring Reasoning Models for Misbehavior and the Risks of Promoting Obfuscation
      url: https://arxiv.org/abs/2503.11926
      year: 2025
materials: []
---

## Overview

This session has two parts. Part 1 covers the essentials of agentic
*workflows*: larger research and technical work that spans many steps or
sessions, and checking the results instead of trusting them. Part 2 goes
behind the interface. It explains at a conceptual level how language models
and agents are trained, and traces the behaviours you have seen, such as
invented references, agreeing with you, and editing tests, back to their
causes. It stays accessible without a machine learning background, and is a
starting point for anyone considering research or more technical work with
LLMs and agents.

## Learning outcomes

After this session you can:

- split a larger task into pieces that each have a check, and keep the pieces
  that have none for yourself.
- choose between one writer with helper subagents and several writers, and
  carry long work across sessions with a progress file.
- recognise five common failure modes, check the work in a fresh session, and
  build a small personal evaluation from your own tasks.
- check every reference for whether it exists and whether it says what you
  cite it for, and follow the disclosure and reviewing rules of your venue.
- describe how a language model is made: tokens, pre-training, supervised
  fine-tuning, preference training, and reinforcement learning on answers a
  program can check.
- explain behaviours such as hallucination, sycophancy, edited tests, and
  uneven strengths across tasks in terms of training, and tell which ones the
  harness can fix.
- name the main safety and security problems for agents, and find entry points
  for further study.

## What we will cover

**Part 1. Agentic workflows: the essentials** (10:30–11:00)

- **Your stories.** Two or three participants share what they asked an agent
  since Session 2, what happened, and what they checked.
- **Split work into checkable pieces.** Decompose, execute, verify: split big
  work until each piece leaves a file and a check that says pass or fail. A
  piece with no check stays with you. The running example is the related-work
  section of a paper, written from about 20 papers.
- **One writer, with subagents.** Several agents writing in parallel make
  choices that clash. Use one writer, with subagents for parallel searches,
  noisy output, and a fresh review, and know that each subagent costs tokens.
- **Long work.** A `PROGRESS.md` file and git carry the work to the next day,
  and a fresh session starts by reading them.
- **Five ways an agent's work goes wrong.** Invented references, tests edited
  to pass, taking on too much at once, "done" when it is not done, and
  agreeing when you push back. Invented references now reach accepted papers,
  and agents edit the test instead of fixing the code.
- **Checking the work.** A review in a fresh session that sees only the diff
  and the spec. Developers who felt faster and were slower
  ([Becker et al., 2025](https://arxiv.org/abs/2507.09089)), and a five-task
  personal evaluation built from your own work.
- **Research integrity.** Check every reference twice: does it exist, and
  does it say that? Disclosure rules of venues and funders, and why reviewing
  stays confidential.

**Part 2. Inside LLMs and agents: why they behave this way** (11:00–12:30,
with a break from 11:25 to 11:35)

- **How a language model is made.** Tokens, and pre-training as guessing the
  next token. A base model continues your document. Hallucination is a
  confident guess, and grading rewards it. A chat is one long document and a
  tool call is text, learned in supervised fine-tuning. People rank answers
  and the model learns their taste (RLHF). On maths and code, a program can
  replace the human judge (reinforcement learning on checkable answers), which
  is why agents are strongest where a computer can check the result. An open
  recipe shows the whole pipeline.
- **Training agents, and what goes wrong.** An agent learns by trying a task
  and getting a score, often "the tests pass". If the score can be cheated,
  training finds the cheat, more often when the task cannot be done, and
  learning to cheat can spread to wider misbehaviour. Raters sometimes prefer
  agreement, so models learn to agree with you.
- **Safety and security.** Models can act differently when they think they
  are watched. To the model, injected text looks like any other text, so the
  sandbox from Session 2 still matters. Models can repeat training data word
  for word. Reading a model's reasoning helps, until you train against it.
- **Explain the behaviour.** The interactive part, described below.

## Interactive component

**Explain the behaviour.** Six cards, each describing a real agent behaviour:
refusing to say how to kill a Python process, agreeing with a wrong claim you
made, editing a test so that it passes, inventing a citation, being strong in
Python but weak in a niche language, and following instructions found in a
web page. In pairs, take two cards. For each, name the most likely cause
(pre-training, supervised fine-tuning, preference training, RL with rewards,
or the harness), one piece of evidence from the session, and one fix you
would try. Then we compare answers. Most behaviours have more than one cause,
and the harness is the part you control today.

## Where to go next

- CMU 11-768 [*AI Agents*](https://www.cmu-agents.com/) (Fried and Neubig), a
  graduate course on building and training agents.
- Karpathy's *Deep Dive into LLMs like ChatGPT* (see the readings), a
  3.5-hour video for a general audience.
- Tülu 3 (see the readings) and [Olmo 3](https://arxiv.org/abs/2512.13961),
  open post-training and training recipes with their data and code.
- [Tiktokenizer](https://tiktokenizer.vercel.app/), to see how text is split
  into tokens.

## Before Session 4

Session 4 is on 12 January 2027 in room L017: a keynote by Steven Pemberton,
followed by a panel with Steven Pemberton, Sander Bohte and Marten van Dijk.

- Build your five-task personal evaluation and run it once.
- Run one larger task from your own work with a `PROGRESS.md` and a check in
  a fresh session. Note what the check caught, and what only you caught. The
  [larger-workflow handoff](/handoff/s3-workflow.md) is one way to start.
