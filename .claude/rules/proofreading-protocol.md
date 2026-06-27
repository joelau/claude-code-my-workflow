---
paths:
  - "papers/**"
  - "quality_reports/**"
---

# Proofreading Agent Protocol

**Every paper under review SHOULD be proofread before the substantive review report is finalised.**

**CRITICAL RULE: The agent must NEVER apply changes directly to the paper. It proposes all changes for review first.**

## What the Agent Checks

1. **Grammar** — subject-verb agreement, missing articles, wrong prepositions
2. **Typos** — misspellings, search-and-replace corruption, duplicated words
3. **Consistency** — terminology, capitalisation of recurring proper nouns, citation style
4. **Academic quality** — informal abbreviations, missing words, awkward phrasing

## Three-Phase Workflow

### Phase 1: Review & Propose (NO EDITS)

Each agent:
1. Reads the entire file
2. Produces a **report** with every proposed change:
   - Location (page / paragraph / line number where available)
   - Current text
   - Proposed fix
   - Category (grammar / typo / consistency / academic quality)
3. Saves report to `quality_reports/proofread_FILENAME.md`
4. **Does NOT modify any source files**

### Phase 2: Review & Approve

The user reviews the proposed changes:
- Accepts all, accepts selectively, or requests modifications
- **Only after explicit approval** does the agent proceed

### Phase 3: Apply Fixes

Applies only approved changes — but only if the paper is in an editable format the user owns (e.g. a `.md` draft they're co-authoring). For a paper under blind review, fixes are returned as recommendations only.
