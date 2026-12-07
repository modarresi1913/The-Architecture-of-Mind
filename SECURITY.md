# Security Policy

## Reporting a Vulnerability

This is a research documentation repository. Security vulnerabilities in the traditional software sense are unlikely. However, the following issues are treated as security-relevant:

- **Provenance or integrity violations**: detection of fabricated citations, fabricated experimental data, or misattributed source material.
- **License violations**: detection of redistributed material whose rights are uncertain or restricted.
- **Personal information exposure**: detection of private contributor information published without consent.
- **Compromised credentials**: detection of accidentally committed secrets, tokens, or credentials.

If you discover any of these issues, please **do not open a public Issue**. Instead, report privately to the maintainer via the contact mechanisms on the maintainer's GitHub profile or website.

## Response Time

The maintainer will acknowledge receipt within 7 days and provide an initial assessment within 30 days. Critical issues (e.g., provenance violations affecting published claims) will be prioritized.

## Provenance and Integrity

This repository's primary "security" concern is scientific integrity. All contributors must:

- Verify citations against primary sources before submission
- Label unverified sources as UNVERIFIED
- Distinguish recovered original text from new synthesis
- Never fabricate data, results, or citations
- Never reconstruct missing source material without explicit labeling

Suspected violations should be reported privately. Confirmed violations will be corrected, and the affected files will be marked with a RETIRED or CORRECTED status, with the correction recorded in the relevant file's revision history.

## Scope

This policy applies to:
- All files in this repository
- All Issues, Pull Requests, and Discussions
- All metadata, including CSV registers and citation files

## Out of Scope

- Theoretical disagreements (these belong in Issues, not security reports)
- Formatting or stylistic issues (these belong in PRs)
- General questions about the research (these belong in Discussions)
