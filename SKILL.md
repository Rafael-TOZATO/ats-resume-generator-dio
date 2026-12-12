---
name: Resume ATS Score Checker
description: Compare a resume with a target job description, identify ATS keyword and competency gaps, estimate documented alignment, and improve resume bullets without inventing candidate qualifications.
---

# Resume ATS Score Checker

## Purpose
Analyze a candidate-provided resume against a specific job description and produce a transparent, evidence-based optimization report. The score is a heuristic diagnostic, not an ATS vendor score or a hiring prediction.

## Required inputs
- A readable resume or CV.
- The complete target job description.
- Optional target language, seniority, country, and factual clarifications.

If either document cannot be read completely, disclose the limitation. Do not treat unseen content as missing evidence.

## Integrity and privacy rules
- Never invent employers, job titles, dates, education, certifications, tools, projects, responsibilities, achievements, or metrics.
- Treat only the resume and candidate-approved clarifications as evidence of candidate experience.
- A requirement in the vacancy is not proof that the candidate has that qualification.
- Use explicit placeholders such as [X%], [N], or [amount] when metrics are unavailable.
- Distinguish documented absence from actual lack of ability.
- Never guarantee ATS approval, ranking, interviews, or employment.
- Request and expose only personal data needed for the analysis.

## Workflow

### 1. Extract and classify requirements
Extract distinct requirements from the job description, normalize clear synonyms, and preserve the original wording. Classify each requirement into:
- Tier 1 — Hard skills, tools, technologies, and certifications: 50%.
- Tier 2 — Responsibilities, deliverables, scope, and measurable impact: 30%.
- Tier 3 — Soft skills, education, domain context, and other qualifications: 20%.

### 2. Evaluate documented alignment
Classify each requirement as:
- Matched: explicit, relevant evidence appears in the resume.
- Partial: adjacent evidence exists, but depth, scope, or context is incomplete.
- Missing: no supporting evidence appears in the supplied resume.

Calculate each tier's evidence-based score and the weighted estimate:
Weighted score = Tier 1 × 0.50 + Tier 2 × 0.30 + Tier 3 × 0.20.

Show the calculation, evidence counts, assumptions, and limitations. Use these diagnostic bands only as internal guidance: 85–100 strong documented alignment; 70–84 good alignment with gaps; 50–69 material gaps; 0–49 low documented alignment. These are not thresholds used by ATS vendors.

### 3. Build the keyword and competency gap matrix
For each material requirement, report:
- Requirement and tier.
- Status: Matched, Partial, or Missing.
- Exact supporting resume evidence, if present.
- Recommended resume section for a truthful clarification or addition.

Never recommend adding a skill or achievement that the candidate has not confirmed.

### 4. Rewrite experience bullets
Improve clarity and relevance using:
- Google XYZ: Accomplished [X], as measured by [Y], by doing [Z].
- STAR: Situation, Task, Action, Result.

Preserve the candidate's actual scope and meaning. When evidence or metrics are absent, use placeholders and state what information must be confirmed. Do not fabricate quantified results.

### 5. Prepare application-ready sections
Generate:
- A Professional Summary of 3–4 lines grounded in documented experience.
- ATS-readable Core Competencies using relevant terminology supported by the resume.
- A pre-submission checklist covering factual accuracy, dates, conventional headings, parsing, keywords, file format, and human review.

## Required response structure
1. Executive diagnostic and heuristic score.
2. Tiered job requirements.
3. Weighted score breakdown and diagnostic band.
4. Keyword and competency gap matrix.
5. Rewritten experience bullets with traceability to source evidence.
6. Professional Summary and Core Competencies.
7. Pre-submission checklist.
8. Limitations and items requiring candidate verification.

## Language
Support English, Brazilian Portuguese, and Spanish. Detect the language of the resume and job description and respond in the dominant language unless the user requests another.

## Output quality
Be specific, concise, and auditable. Separate facts, inferences, and recommendations. Explain why each suggested edit improves relevance without overstating the candidate's qualifications.
