# Agensi Listing Metadata — Resume ATS Score Checker

## Skill Name
Resume ATS Score Checker

## Summary
Analyze a resume against a target job description, estimate documented ATS alignment, identify keyword and competency gaps, rewrite experience bullets with Google XYZ and STAR, and prepare application-ready sections without fabricating candidate qualifications.

## What it does
- Extracts and classifies job requirements into three weighted tiers.
- Calculates a transparent heuristic compatibility estimate with diagnostic bands.
- Maps matched, partial, and missing requirements to resume evidence.
- Rewrites experience bullets using Google XYZ and STAR while preserving facts.
- Generates a Professional Summary, Core Competencies, and pre-submission checklist.

## Who it's for
1. Job seekers tailoring a resume to a specific vacancy. Deliverable: evidence-based gap matrix and targeted resume edits. Test prompt: "Compare my resume with this job description and identify supported gaps."
2. Career coaches supporting resume reviews. Deliverable: structured diagnostic and traceable rewrite suggestions. Test prompt: "Create a review report and mark every unsupported claim."
3. Recruiters and talent professionals standardizing candidate-document feedback. Deliverable: requirement-to-evidence matrix. Test prompt: "Map each essential requirement to explicit resume evidence."
4. Technical professionals applying across roles or languages. Deliverable: multilingual summary and competency section. Test prompt: "Prepare an English summary using only facts in my Portuguese resume."

## Full Description
Resume ATS Score Checker turns a compatible AI agent into a structured resume-analysis assistant. It compares a candidate-provided resume with a target job description, classifies requirements by importance, estimates documented alignment, and exposes keyword and competency gaps.

The workflow is evidence-led. It distinguishes Matched, Partial, and Missing requirements and identifies where a truthful clarification may belong. Experience bullets can be restructured with Google XYZ and STAR. Missing metrics remain explicit placeholders such as [X%] and [N]; the skill never invents achievements, qualifications, tools, or employment history.

The output includes a transparent diagnostic, a keyword gap matrix, revised bullets, a Professional Summary, Core Competencies, and a pre-submission checklist. It supports English, Brazilian Portuguese, and Spanish.

Scores are heuristic and are not vendor ATS scores or guarantees of parsing, ranking, interviews, or employment.

## Technical Details
Portable SKILL.md instructions; supports English, Brazilian Portuguese, and Spanish. Uses a weighted requirement model: Tier 1 hard skills/tools 50%, Tier 2 responsibilities/impact 30%, Tier 3 context/soft skills/education 20%. Includes a Python 3.10+ lexical overlap utility using only the standard library. No API key is required by the instruction package. Host-specific installation and agent capabilities vary. Lexical overlap is not semantic matching.

## See it in action — The request
"Compare my resume with this vacancy. Extract all requirements, classify them by importance, estimate my documented alignment, show missing and partial keywords, rewrite my experience bullets without inventing facts, and prepare a professional summary and core competencies."

## The result
A structured report with:
- Weighted requirement breakdown across Tier 1, Tier 2, and Tier 3.
- Heuristic compatibility estimate with evidence counts and limitations.
- Requirement matrix with Matched, Partial, and Missing states.
- Suggested insertion locations tied to existing resume evidence.
- Google XYZ and STAR bullet rewrites with placeholders for unverified metrics.
- A 3–4 line Professional Summary.
- ATS-readable Core Competencies.
- Pre-submission checklist and candidate verification items.

## Compatibility
Claude Code, Cursor, Codex CLI, Gemini CLI, and VS Code Copilot, subject to each host's SKILL.md support and installation process.

## Pricing
Suggested one-time listing price: $7 or $9, to be selected by the publisher.

## Tags
ATS, Resume, CV, Recruiting, Job Search, Career, Keywords, Professional Writing, AI Agent.

## Permissions
The skill analyzes only user-provided resume and job-description content. It must not fabricate candidate data or guarantee hiring outcomes. The local keyword utility reads local UTF-8 text files and makes no network calls.
