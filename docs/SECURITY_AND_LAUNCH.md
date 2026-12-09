# Security and launch requirements

Status: design prototype only. No real patient information may be submitted. This is a planning document, not a compliance certification.

## Data flow
Current: static pages, fixed fictional contact fields, local demo state only. No network submission.
Proposed: public static site -> separately hosted, approved secure form endpoint -> approved practice mailbox. No patient database or staff dashboard planned. Assess delivery failure handling before launch.

## Release gates
- Practice confirms field requirements, recipient and authorized users.
- Document HIPAA applicability and risk analysis with practice's qualified advisor.
- Execute applicable BAAs and verify covered services and configurations.
- Consumer Gmail must not receive patient details. Use approved mailbox and secure transport; verify delivery safeguards and access controls.
- Require individual accounts, MFA, least privilege and documented access reviews.
- Do not send PHI through public static hosting, analytics, URLs, source control, or diagnostic logs.
- Implement server-side validation, abuse protection, safe error handling, and delivery failure handling.
- Test with fictional data only until authorized release.
- Document incident response, retention, disposal, recovery, vendor inventory and audit evidence. Keep actual evidence and agreements in private practice-controlled storage.
- Review historical Wix submissions and migration with authorized staff.
- Verify bilingual copy, privacy notice, accessibility, redirects, DNS and rollback.
- Keep staging noindex; noindex is not access control.
- Obtain practice approval before enabling real submissions or switching DNS.

## Budget
Preferred recurring infrastructure below $150/year; hard ceiling below $468/year. Estimates exclude labor, taxes and professional compliance review. No new services purchased in this phase.
