# Resume ATS Score Checker

Portable AI-agent skill for evidence-based resume analysis against a target job description.

## Contents
- `SKILL.md`: five-stage workflow and integrity rules.
- `references/ats-scoring-rubric.md`: weighted scoring rubric and ATS-safe headings.
- `scripts/ats_keyword_matcher.py`: standard-library lexical overlap utility.

## Workflow
1. Extract job requirements into Tier 1 hard skills/tools (50%), Tier 2 responsibilities/impact (30%), and Tier 3 context/soft skills/education (20%).
2. Calculate a transparent heuristic compatibility estimate.
3. Map requirements as Matched, Partial, or Missing, with evidence and insertion targets.
4. Rewrite experience bullets using Google XYZ and STAR without inventing candidate facts.
5. Produce a Professional Summary, Core Competencies, and pre-submission checklist.

## Local utility
Requires Python 3.10+ and no third-party packages:

```bash
python scripts/ats_keyword_matcher.py --resume resume.txt --jd job-description.txt
python scripts/ats_keyword_matcher.py --resume resume.txt --jd job-description.txt --json
```

The utility measures lexical overlap only. It is not a semantic ATS score and does not establish proficiency.

## Agent compatibility
Designed for agent environments that support portable `SKILL.md` instructions, including Claude Code, Cursor, Codex CLI, Gemini CLI, and VS Code Copilot. Host-specific installation behavior may vary.

## Integrity
All scores are heuristic. No ATS acceptance, interview, ranking, or employment outcome is guaranteed. Candidate metrics and qualifications must never be fabricated.
