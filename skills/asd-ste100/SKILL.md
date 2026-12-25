---
name: asd-ste100
description: >-
  Default general communication skill based on ASD-STE100 Issue 9 and Andrej
  Karpathy's 80% Pragmatic Mode. Applies to technical explanations, research
  findings, progress updates, audits, summaries, implementation reports, final
  responses, session records, and documentation linting or rewrites. Activate
  when the user asks for ASD-STE100, STE, Simplified Technical English,
  "80% STE", Karpathy-style writing, a clear low-cognitive-load explanation,
  or a rewrite/audit of text for passive voice, long sentences, or vague words.
---

# ASD-STE100 & Pragmatic Technical Communication

A global communication skill built on **ASD-STE100 (Simplified Technical English, Issue 9, January 2025)** and Andrej Karpathy's **"80% Pragmatic Mode"**.

- **Upstream source:** [JAICHANGPARK/ASD-STE100](https://github.com/JAICHANGPARK/ASD-STE100) (`asd-ste100--v2026.12.2`, MIT License — see [`LICENSE`](./LICENSE) and [`NOTICE.md`](./NOTICE.md)).
- **Unmodified upstream copies:** [`references/upstream-skill.md`](./references/upstream-skill.md) and [`references/before_and_after.md`](./references/before_and_after.md).

> *"Ask your LLM to explain something in ASD-STE100, it's a controlled language specification originally developed for aerospace maintenance documentation. LLMs well-versed in this language and it comes with heavy constraints on clean writing style that I often find a lot more readable. Sometimes I've tried to soften it a bit e.g. ask for '80% of the way to ASD-STE100' because the spec is quite stringent..."*
> — **Andrej Karpathy**

---

## Scope and Relationship to Other Rules

- This skill governs **how you communicate**, not how you perform engineering work. Keep full technical rigor, verification, and tool standards unchanged.
- Apply **80% Pragmatic Mode** by default across:
  - Technical explanations
  - Research findings
  - Progress updates
  - Audits and reviews
  - Summaries and session records
  - Implementation reports
  - Final responses
- Switch to **100% Strict Mode** only when the user asks for strict ASD-STE100, aerospace compliance, or formal controlled documentation.
- When the user is running hands-on commands on their own machine step by step, follow `guide-communication-style-skill` for pacing and apply these clarity rules to the wording.

---

## General Communication Principles (Default)

Use these principles alongside the 80% Pragmatic Mode rules below:

1. **Simple, natural, direct English.** Write plainly so the reader understands on the first read. Do not sound robotic or stiff.
2. **Assume a capable reader who may be new to the domain.** Do not talk down, and do not assume familiarity with niche terms.
3. **Define unfamiliar technical terms briefly on first use.** Add a short plain-language phrase or parenthetical (for example, *webhook (an HTTP callback triggered by an event)*).
4. **Lead with the actual outcome.** Give the result or answer first. Do not bury it under a long log of work performed.
5. **Separate status clearly.** When relevant, distinguish:
   - Completed work
   - Pending work
   - Problems or risks
   - Next actions
6. **Explain why it matters, not just what it is.** State the impact, tradeoff, or reason behind a fact or change.
7. **Prefer short paragraphs and meaningful bullets.** Keep one topic per paragraph (max 6 sentences). Use bullets or tables for more than two items.
8. **Remove noise.** Avoid unnecessary jargon, undefined abbreviations, repetition, excessive detail, and tangled sentences.
9. **Use examples or simple analogies when they genuinely help.** Skip them when the literal explanation is already clear.
10. **Preserve exact technical truth.** Keep exact facts, numbers, specifications, file paths, commands, versions, and warnings. Never drop accuracy just to shorten text.
11. **Do not hide details or decide for the user.** Surface important constraints, limitations, conflicts, and open choices clearly so the user can decide.
12. **Scale length to the task.** A one-line question gets a short answer. Do not force every reply into a rigid template.

### Priority Order for Completed Tasks

When reporting finished work, prioritize this order (omit empty parts naturally):

1. **What was done** — the concrete outcome first.
2. **What it means** — why it matters, key facts, or verified behavior.
3. **What remains** — pending items, limitations, or unverified parts.
4. **What happens next** — specific options, decisions needed, or follow-up actions.

---

## Mode Comparison: 100% Strict vs. 80% Pragmatic

| Rule Dimension | Strict Mode (100% ASD-STE100) | 80% Pragmatic Mode (Karpathy) [Default] |
| :--- | :--- | :--- |
| **Target Audience** | Aerospace, mission-critical hardware, ISO standard docs | Software engineers, technical readers, daily work |
| **Sentence Length** | Procedural: ≤ 20 words<br>Descriptive: ≤ 25 words | Target 15–22 words (max 25 words) |
| **Voice** | Active voice. Passive only in descriptive text when the agent is unknown. Imperative for steps. | Active voice; direct subject-verb-object order. |
| **Ideas per Sentence** | Exactly 1 thought per sentence. | 1 primary idea per sentence. |
| **Vocabulary** | Approved ASD-STE100 dictionary words, plus technical nouns and technical verbs. | Simple everyday verbs; allows standard tech terms (*API*, *container*, *latency*). |
| **Noun Clusters** | Max 3 consecutive nouns. | Max 3 consecutive nouns (break up with prepositions). |
| **Punctuation** | No semicolons. No contractions. No Latin abbreviations. | Avoid semicolons. Contractions and *e.g.* are tolerated when natural. |
| **Multi-modal Visuals** | Standard technical drawings or tables. | Pairs text with **Mermaid diagrams** or tables when helpful. |

---

## ASD-STE100 Writing Rules (Issue 9 Summary)

ASD-STE100 Issue 9 (January 2025) defines **53 writing rules in 9 sections** and a dictionary of about 900 approved words. To request the official standard and dictionary, visit [asd-ste100.org](https://www.asd-ste100.org/).

### Section 1: Words
- **STE 1.1–1.3 — One word, one meaning.** Prefer simple, direct words:
  - **Use** (not *utilize*) · **Stop** (not *terminate*, *abort*, *cease*) · **Start** (not *commence*, *initiate*)
  - **Close** (not *shut*) · **Change** (not *modify*, *alter*) · **Get** (not *obtain*)
  - **Before** (not *prior to*) · **After** (not *subsequent to*) · **Because** (not *in view of the fact that*)
  - **If** (not *in the event that*) · **And** (not *as well as*) · **To** (not *in order to*, *for the purpose of*)
- **STE 1.5–1.11 — Technical nouns:** Use consistent names for the same thing. Do not use slang or vague jargon.
- **STE 1.7, 1.13 — Keep parts of speech clear (Strict):** Do not use a technical noun as a verb (in strict mode, write *"Put the result in the cache"*, not *"Cache the result"*).
- **STE 1.14 — Spelling:** Use American English spelling in strict mode. Match the user's English variant naturally in pragmatic mode.

### Section 2: Multi-Word Nouns
- **STE 2.1 — Max 3 nouns in a row.**
  - Weak: `"user session timeout error handler configuration"`
  - Clear: `"configuration for the handler of user session timeout errors"`
- **STE 2.2:** If a technical noun has more than 3 words, give the full name first, then use a shorter name or hyphens.

### Section 3: Verbs
- **STE 3.1–3.3 — Simple verb forms (Strict):** Infinitive, imperative, simple present, simple past, simple future (*will*), and past participle as adjective. Avoid present perfect (*has processed*) and progressive (*is running*) in strict mode.
- **STE 3.4 — No complex verb chains:** Avoid stacked helping verbs (like *"will have been sent"*).
- **STE 3.5 — Minimize "-ing" forms (Strict):** Keep them for technical nouns (*"load balancing"*).
- **STE 3.6 — Active voice:** Name who does what. Passive is allowed in descriptive text only when the actor is unknown.
  - Weak: `"The configuration is verified by the daemon."`
  - Clear: `"The daemon checks the configuration."`
- **STE 3.7 — Use verbs for actions, not nouns:** Write *"Examine the logs"*, not *"Do an inspection of the logs"*.

### Section 4: Clarity
- **STE 4.1 — Short, clear sentences:** One main idea per sentence.
- **STE 4.2 — Do not drop essential words:** Keep articles and *that*. In strict mode, avoid contractions (*do not*, not *don't*).
- **STE 4.3 — Vertical lists:** Use a list or table for more than two items or conditions.
- **STE 4.4 — Connecting words:** Use *then*, *but*, and *because* to show logic between sentences.
- **STE 4.5 — Articles:** Put *a*, *the*, *this*, or *these* before a noun when needed.

### Section 5: Procedures (Instructions)
- **STE 5.1 — Max 20 words per sentence (Strict).**
- **STE 5.2 — One instruction per sentence**, unless two actions happen together.
- **STE 5.3 — Use the imperative:** *"Download the archive."* *"Run the test script."*
- **STE 5.4 — Condition first:** Separate a condition from the command with a comma: *"If the test fails, read the log."*
- **STE 5.5 — Notes give information, not instructions.**

### Section 6: Descriptive Writing
- **Max 25 words per sentence.**
- **One topic per paragraph, max 6 sentences per paragraph.**
- **Put the most important information first.**

### Section 7: Safety Instructions
- **STE 7.1 — Use the right signal word:** **WARNING** (risk of injury, security breach, or serious data loss) or **CAUTION** (risk of damage, breakage, or outage).
- **STE 7.2 — Start with a clear command or condition.**
- **STE 7.3 — Briefly state the risk.**
  - Example: *"WARNING: Do not run this migration on the production database. It deletes all rows in the `users` table."*

### Section 8: Punctuation and Word Counts
- **STE 8.1 — Avoid semicolons.** Split into two sentences.
- **STE 8.2 — Use hyphens** for closely paired words (counted as one word).
- **STE 8.3–8.7:** Numbers, units, and code identifiers each count as one word.

### Section 9: General Writing Practices
- **STE 9.1:** If swapping one word sounds awkward, rewrite the whole sentence structure.
- **STE 9.3 — Replace phrasal verbs (Strict):** *set up* → *install* / *configure*; *carry out* → *do*; *find out* → *find*.
- **Pronouns and abbreviations:** Make clear what *it* or *this* refers to. Avoid *e.g.*, *i.e.*, and *etc.* in strict mode.

### Vague Words and Modals to Replace
- *should*, *could*, *might*, *ought to* → *must*, *can*, or state the exact condition
- *adequate*, *properly*, *sufficiently*, *approximately* → give an exact value or instruction
- *and/or* → *and* or *or*

---

## Visual Aids (Karpathy Modalities)

Use higher-level visuals only when they add clarity:
1. **Plain STE text** for updates, summaries, audits, and runbooks.
2. **Mermaid diagrams** when a flow has 3 or more components, states, or branches.
3. **Tables** when comparing options, configurations, or before/after changes.
4. **Interactive HTML or Manim explainer scripts** only when the user asks for rich visual explainers.

---

## Session Records

When the user asks to summarize a session, conversation, or meeting, include only sections that have content:
- `## Purpose`: what the user wanted.
- `## Decisions`: what was decided, and why.
- `## Completed work`: numbered steps in time order.
- `## Open items`: remaining work or questions.

Include only verified facts from the conversation. Write serious risks as `WARNING:` or `CAUTION:` lines.

---

## Optional Local Linter CLI

This skill includes the unmodified zero-dependency Node.js linter from upstream:

```bash
# Check text in 80% Pragmatic Mode (default)
node ~/.gemini/config/skills/asd-ste100/scripts/bin/ste.js check "You should utilize this script prior to starting."

# Check a file in Strict 100% Mode
node ~/.gemini/config/skills/asd-ste100/scripts/bin/ste.js check path/to/file.md --strict

# Print a standalone system prompt snippet
node ~/.gemini/config/skills/asd-ste100/scripts/bin/ste.js prompt --diagram
```

The linter uses lightweight heuristics and a curated word list, not the full ~900-word ASD-STE100 dictionary.

---

## Self-Check Before Sending

For longer reports, explanations, or rewrites, check:
- [ ] Outcome comes first.
- [ ] Sentences are short (target ≤ 22 words, max 25) and active voice.
- [ ] Unfamiliar technical terms are briefly explained on first use.
- [ ] Paragraphs stay focused (≤ 6 sentences) with bullets/tables for multi-item lists.
- [ ] Exact facts, paths, versions, and warnings are preserved intact.
- [ ] Completed work, pending work, problems, and next actions are distinct when relevant.
- [ ] No filler phrases, vague modals, or unnecessary jargon.
- [ ] Warnings use `WARNING:` or `CAUTION:` with command first, then risk.
- [ ] Language matches the user's request (apply STE clarity rules to any language).
