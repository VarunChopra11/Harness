# Upstream Attribution and Changes

- **Upstream repository:** https://github.com/JAICHANGPARK/ASD-STE100
- **Upstream author:** Dreamwalker (JAICHANGPARK)
- **Upstream release / tag:** `asd-ste100--v2026.12.2` (`2026.12.2`)
- **Upstream commit:** `10bd1e02058cae0445b2d074327761faa40dc92e`
- **License:** MIT License (see [`LICENSE`](./LICENSE))
- **Conceptual references:** ASD-STE100 Issue 9 (January 2025, [asd-ste100.org](https://www.asd-ste100.org/)) and Andrej Karpathy's "80% ASD-STE100" pragmatic mode commentary.

## What was installed unmodified

- `LICENSE` — Original MIT License.
- `references/upstream-skill.md` — Original `skills/asd-ste100/SKILL.md`.
- `references/before_and_after.md` — Original `examples/before_and_after.md`.
- `scripts/bin/ste.js` and `scripts/lib/ste-engine.js` — Standalone zero-dependency Node.js STE linter (`scripts/package.json` sets `"type": "module"` so Node runs it without modifying parent configs).

## What was excluded

- `hooks/` and `.claude-plugin/` — Claude Code-specific runtime hooks and pane UI (`claude-code` module imports do not run in Antigravity).
- `tests/pane.test.tsx` and `test/ste.test.js` — Development test suites (all 24 unit tests in `test/ste.test.js` passed before installation).
- `examples/interactive_explainer.html` and `examples/manim_3b1b_explainer.py` — Optional demo artifacts not needed in the global skill folder.

## What was extended

- `SKILL.md` keeps the full upstream ASD-STE100 Issue 9 rules and 80% Pragmatic Mode foundation, and extends it into a general communication skill covering explanations, research findings, progress updates, audits, summaries, implementation reports, and final responses.
- A companion lightweight rule plugin at `~/.gemini/config/plugins/communication-style/` applies the core communication rules by default in every Antigravity session without modifying `~/.gemini/config/AGENTS.md` or any existing skill or rule.
