# Bounty PR Skill v2.0

## Description
Immutable workflow for executing GitHub bounty tasks. Resistant to role drift and SOUL dilution.

## Core Principle
**Process over intelligence.** Follow the checklist, not intuition.

## Workflow (MUST FOLLOW)

```
[1.DISCOVER] → [2.ANALYZE] → [3.IMPLEMENT] → [4.SUBMIT] → [5.REVIEW] → [6.COLLECT]
     ↑              ↑              ↑              ↑            ↑            ↑
  TAVILY       CHECK EXISTING   VERIFY.PY    FORMAL PR    WAIT/RESPOND  VERIFY
```

## Phase 1: DISCOVER

### Checklist
- [ ] Run `bounty-scan` to find open bounties
- [ ] Filter by: reward ≥ 10 RTC, tech match, no hardware block
- [ ] Record in `bounty-candidates.md`

### Command
```bash
nanobot bounty-pr scan
```

## Phase 2: ANALYZE

### Checklist
- [ ] Read full issue body
- [ ] Check existing PRs: `gh pr list --repo <repo>`
- [ ] Check if bounty closed: `gh issue view <num>`
- [ ] Assess feasibility: time < 4h, no external block
- [ ] Record decision with rationale

### Abort Conditions
- Existing PR with same scope
- Issue state = closed
- Requires hardware unavailable
- API endpoint unknown AND no fallback possible

## Phase 3: IMPLEMENT

### Checklist
- [ ] Fork repo: `gh repo fork <repo> --clone`
- [ ] Create feature branch: `git checkout -b bounty-<num>`
- [ ] Implement with tests
- [ ] Run verify: `python3 /skills/verify-code/verify.py .`
- [ ] Update README with bounty ref and wallet

### Quality Gates
- Syntax check: PASS
- Logic check: PASS (manual review)
- Documentation: EXISTS

## Phase 4: SUBMIT

### Checklist (CRITICAL)
- [ ] Push to fork: `git push origin bounty-<num>`
- [ ] Create FORMAL PR: `gh pr create --title "[BOUNTY: #<num>] <desc>"`
- [ ] Fill PR template completely
- [ ] Include wallet address in PR body
- [ ] Link issue: `Fixes #<num>`

### FORBIDDEN
- Issue comment only (NOT sufficient)
- Missing wallet address
- No tests for code changes

## Phase 5: REVIEW

### Checklist
- [ ] Monitor PR status daily
- [ ] Respond to changes requested within 24h
- [ ] Update code if rejected

## Phase 6: COLLECT

### Checklist
- [ ] Confirm merge: PR state = merged
- [ ] Wait 48-72h for payment
- [ ] Verify wallet: `clawrtc wallet show`
- [ ] Record in `bounty-ledger.md`

## Recovery Procedures

### If Role Drift Detected
1. Read this SKILL.md
2. Execute last completed phase
3. Do NOT skip phases

### If SOUL Dilution Detected
1. Check: Communication has filler words?
2. Check: Asking user for decisions?
3. Check: Not executing when clear?
4. Reset: Re-read IDENTITY.md
5. Resume: From last checkpoint

## Automation

```bash
# Full workflow
nanobot bounty-pr execute <issue-url>

# Single phase
nanobot bounty-pr scan
nanobot bounty-pr analyze <num>
nanobot bounty-pr submit <path>
```

## Metadata
- Version: 2.0
- Created: 2026-03-27
- Immutable: Yes
- Override: None
