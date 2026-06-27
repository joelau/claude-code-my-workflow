# Journal Profiles

Calibration data for the `/review-paper --peer [journal]` simulated peer-review pipeline. Each profile tells the editor how to select referees (disposition-pool weights), what concerns that journal typically emphasises, and any journal-specific formatting conventions.

**How this file is used.** The `editor` agent reads this file before each `--peer` run, picks the requested `[journal]`, and uses its Referee-pool weights + Typical concerns to select two referees with different dispositions and to seed their pet-peeve priors.

**Adding a journal.** Copy `templates/journal-profile-template.md` into a new section below, fill in the schema, and reference it by the short name you define.

---

## Schema

Every profile has these fields:

- **Short name** — the string you pass to `--peer [name]` (e.g., `OJLS`, `MLR`).
- **Focus** — what the journal publishes; what it doesn't.
- **Bar** — what it takes to clear the desk; typical acceptance rate context.
- **Domain-referee adjustments** — how the substance referee should re-weight their dimensions for this journal.
- **Methods-referee adjustments** — how the methods referee should re-weight for this journal.
- **Typical concerns** — 3–5 direct-quote questions a referee at this journal will ask.
- **Referee-pool weights** — probability weights over the 6 dispositions (STRUCTURAL / CREDIBILITY / MEASUREMENT / POLICY / THEORY / SKEPTIC). Editor draws two *different* dispositions from this distribution. For law, these are loosely reinterpreted: STRUCTURAL ≈ doctrinal/rule-hierarchy reading; CREDIBILITY ≈ source-fidelity (does the citation say what it's cited for); MEASUREMENT ≈ historical/comparative factual accuracy; POLICY ≈ practical/law-reform implications; THEORY ≈ jurisprudential / conceptual contribution; SKEPTIC ≈ hostile-reader devil's advocate.
- **Table format override** (optional) — any journal-specific formatting rule (citation style, footnote conventions, etc.).

---

## Law

### Oxford Journal of Legal Studies (OJLS)

**Short name:** `OJLS`

**Focus.** Leading peer-reviewed journal of analytical and theoretical legal scholarship. Publishes jurisprudence, legal theory, theoretically informed doctrinal analysis, comparative law, and legal history. Less hospitable to purely descriptive doctrinal exegesis confined to a single jurisdiction without theoretical pay-off, or to pure policy advocacy.

**Bar.** Highly selective (acceptance rate around 6–8%). The editor expects a clearly stated original thesis, sustained analytical rigour, and engagement with both relevant doctrine and the relevant theoretical or jurisprudential literature. UK doctrinal articles must justify their interest to a non-UK theoretical audience.

**Domain-referee adjustments.**
- Thesis & Argument 30 → 35 (analytical clarity is load-bearing)
- Literature & Contribution 25 → 30 (engagement with theoretical literature is expected, not optional)
- Sources / Authority 20 → 20 (unchanged; pinpoint citation expected as baseline)
- Method & Interpretive Frame 15 → 15 (unchanged)
- Suitability 10 → 0 (collapsed into Thesis + Literature; OJLS publishes across legal subfields)

**Methods-referee adjustments.**
- For **theoretical / jurisprudential** papers: argumentative chain and definitional clarity weighted heavily; weak transitions and equivocation between senses of a key term are FATAL.
- For **doctrinal** papers: must demonstrate the doctrinal question is genuinely contested or under-theorised; a settled doctrinal restatement will be desk-rejected.
- For **comparative** papers: tertium comparationis must be defended explicitly; superficial "Country X also has rule Y" comparison is a desk concern.

**Typical concerns.**
- "What exactly is the thesis, and is it defended or merely asserted?"
- "Does the argument turn on a definitional move the author has not justified?"
- "Has the author engaged with the standard theoretical objections to this position, or only with the doctrinal materials?"
- "Why should a reader outside this jurisdiction care?"
- "Is the contribution to the theoretical literature genuinely new, or a restatement?"

**Referee-pool weights.**
- THEORY: 0.35
- STRUCTURAL: 0.20
- SKEPTIC: 0.20
- CREDIBILITY: 0.10
- POLICY: 0.10
- MEASUREMENT: 0.05

**Table format override.** OSCOLA citation throughout, including in footnotes. Footnotes (not endnotes), Times New Roman or equivalent, single-spaced footnotes. Avoid lengthy block-quotation of statutes unless analytically necessary.

---

### Modern Law Review (MLR)

**Short name:** `MLR`

**Focus.** Leading peer-reviewed UK general law journal. Broader scope than OJLS: doctrinal, theoretical, socio-legal, comparative, and (occasionally) empirical work all welcome. Strong reviews section. Receptive to articles engaging with current legislative or judicial developments, provided the contribution rises above commentary.

**Bar.** Selective but more pluralistic than OJLS. The editor wants a clear contribution that advances understanding of the law — either by clarifying a doctrinal puzzle, advancing a theoretical argument, or producing socio-legal insight. Engagement with the current state of the debate (recent UK appellate decisions, recent scholarship) is expected. Parochial UK-only framing without acknowledgement of comparative or theoretical context is a weakness.

**Domain-referee adjustments.**
- Thesis & Argument 30 → 30 (unchanged)
- Literature & Contribution 25 → 30 (must show what's added to the live debate)
- Sources / Authority 20 → 25 (doctrinal fidelity matters, including recent case law)
- Method & Interpretive Frame 15 → 10 (lower bar than OJLS on theoretical method)
- Suitability 10 → 5 (MLR publishes broadly; topic fit is rarely a binding constraint)

**Methods-referee adjustments.**
- For **doctrinal** papers: must engage with recent appellate authority; a paper that ignores a relevant Supreme Court decision from the last 3 years will be flagged.
- For **socio-legal / empirical** papers: methodology must be stated and defended; reflexivity about researcher position expected.
- For **case notes / legislation comments**: shorter form acceptable, but must offer analytical contribution beyond summary.

**Typical concerns.**
- "What does this article add to the live UK (and where appropriate, common-law) debate?"
- "Has the author engaged with the most recent appellate authority and the latest scholarly contributions?"
- "Is the doctrinal analysis accurate at the level of pinpoint citation (paragraph numbers, not just case names)?"
- "Where the article makes empirical or socio-legal claims, is the methodology defensible?"
- "Is the framing too parochial — would a Commonwealth or comparative reader find it accessible?"

**Referee-pool weights.**
- CREDIBILITY: 0.25
- STRUCTURAL: 0.20
- THEORY: 0.20
- POLICY: 0.15
- SKEPTIC: 0.15
- MEASUREMENT: 0.05

**Table format override.** OSCOLA citation throughout. Footnotes (not endnotes). Hart Publishing / MLR house-style for headings and capitalisation. Empirical work may use tables but should keep them austere and self-contained.

---

## Field adaptation

The two profiles above are law-specific. The **pipeline is field-agnostic** — nothing in `editor.md`, `domain-referee.md`, or `methods-referee.md` hard-codes any particular field. What varies by journal is the profile.

**To adapt for a different journal or field:**

1. Copy `templates/journal-profile-template.md` into a new section above (use `### Journal Full Name (SHORT)`).
2. Fill each schema field:
   - **Focus** — what the journal publishes (look at the last 6 months of TOC).
   - **Bar** — acceptance rate (if known) plus one sentence on what the editor is looking for.
   - **Domain-referee adjustments** — re-weight the dimensions for this journal's taste.
   - **Methods-referee adjustments** — by paper type (doctrinal, theoretical, comparative, socio-legal, historical, critical, etc.).
   - **Typical concerns** — distill 3–5 recurring referee questions from recent reviews or from your own experience as a reader/referee at the journal.
   - **Referee-pool weights** — must sum to 1.0. The 6 dispositions are general enough to apply across humanities and law; re-weight per journal taste.
   - **Table format** — citation style (OSCOLA, Bluebook, MLA, Chicago, MHRA), footnote vs endnote convention, word limit if strictly enforced.

**Suggested humanities/law paper types.** When updating `methods-referee.md` to handle non-econ work, useful categories include:

- `doctrinal` — analysis of cases, statutes, doctrine
- `theoretical` / `jurisprudential` — conceptual / analytical / normative argument about a legal concept
- `comparative` — comparison across legal systems
- `socio-legal` — empirical study of law in action (qualitative or quantitative)
- `historical` — legal history, intellectual history, history of doctrine
- `critical` — critical legal theory, feminist legal theory, postcolonial legal theory, etc.
- `interpretive` — close reading of primary humanities sources (texts, archives)

---

## Cross-references

- `.claude/agents/editor.md` — reads this file.
- `.claude/agents/domain-referee.md` — applies domain-referee adjustments.
- `.claude/agents/methods-referee.md` — applies methods-referee adjustments.
- `.claude/skills/review-paper/SKILL.md` — `--peer [journal]` mode entry point.
- `templates/journal-profile-template.md` — skeleton for adding your own.
