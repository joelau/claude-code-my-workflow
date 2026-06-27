# Journal Profile Template

Copy this block into `.claude/references/journal-profiles.md` (under the appropriate regional/field section) and fill in every field. Weights for the 6 dispositions must sum to 1.0.

```markdown
### Journal Full Name (SHORT)

**Short name:** `SHORT`

**Focus.** [1-2 sentences: what this journal publishes and what it does NOT publish.]

**Bar.** [1-2 sentences: what it takes to clear the desk. Mention acceptance rate if known.]

**Domain-referee adjustments.**
- Thesis & Argument 30 → [new] ([reason])
- Literature & Contribution 25 → [new] ([reason])
- Sources / Authority 20 → [new] ([reason])
- Method & Interpretive Frame 15 → [new] ([reason])
- Suitability 10 → [new] ([reason])

**Methods-referee adjustments.**
- [Paper-type-specific: e.g., "For `doctrinal` papers: pinpoint citation expected to paragraph level; weak engagement with recent appellate authority is FATAL"]

**Typical concerns.** (3-5 direct-quote questions this journal's referees ask)
- "[Quote]"
- "[Quote]"
- "[Quote]"

**Referee-pool weights.** (must sum to 1.0)
- STRUCTURAL: 0.__
- CREDIBILITY: 0.__
- MEASUREMENT: 0.__
- POLICY: 0.__
- THEORY: 0.__
- SKEPTIC: 0.__

**Table format override.** [Optional: any journal-specific formatting rule. E.g., "No significance stars (APA 7th edition)" or "Three-decimal point estimates". Leave "None specific" if no override.]

---
```

## Disposition reference

The 6 dispositions used across the `--peer` pipeline (with law/humanities reinterpretation):

| Disposition | Prior (law/humanities reading) |
|---|---|
| STRUCTURAL | "Is the doctrinal/argumentative structure sound? Where is the ratio? How do the rules hang together?" |
| CREDIBILITY | "Does the cited authority actually say what it's cited for? Pinpoint citations correct?" |
| MEASUREMENT | "Are the historical / comparative / empirical claims factually accurate?" |
| POLICY | "What follows for law reform, practice, or institutional design?" |
| THEORY | "What's the jurisprudential / conceptual contribution? Is the theoretical framework engaged with seriously?" |
| SKEPTIC | "What would make this argument go away? What's the strongest objection the author hasn't answered?" |

Adjust the weights per journal, not the labels.

## Paper-type categories

Useful categories when adapting `methods-referee.md` for law / humanities work:

- `doctrinal` — analysis of cases, statutes, doctrine
- `theoretical` / `jurisprudential` — conceptual / analytical / normative argument
- `comparative` — comparison across legal systems or traditions
- `socio-legal` — empirical study of law in action (qualitative or quantitative)
- `historical` — legal or intellectual history
- `critical` — critical legal theory, feminist legal theory, postcolonial theory, etc.
- `interpretive` — close reading of primary humanities sources

## Cross-references

- `.claude/references/journal-profiles.md` — the live calibration file.
- `.claude/agents/editor.md` — reads profiles, draws referee dispositions.
- `.claude/skills/review-paper/SKILL.md` — entry point for `--peer [SHORT]`.
