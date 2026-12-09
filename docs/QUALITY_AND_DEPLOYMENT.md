# Quality and deployment checklist
Status: implementation in progress; no browser audit completed.
## Test matrix
- Widths: 320, 375, 390, 768, 1024, 1440, 2560 CSS px.
- Safari iOS, Chrome Android, Safari macOS, Chrome and Firefox desktop.
- Keyboard tab order, visible focus, Escape, skip link, FAQ and language links.
- Screen reader labels, contrast, zoom to 200%, reduced motion, sticky header and bottom bar.
- Fictional appointment demo: no urgency, no acknowledgment, both selected, reset feedback. Confirm no submission network request or persistence.
- Lighthouse targets: performance 95+, accessibility 95+, production SEO 100; manual WCAG 2.2 AA evaluation required.
## Production SEO
Verify address, phone, hours, credentials, services and languages with practice. Inventory existing Wix URLs; map redirects. Add canonical URLs, reciprocal hreflang, sitemap and verified Dentist structured data only to final production pages. Keep prototype noindex; it is public, not access controlled.
## Cloudflare
Practice-owned account, MFA, delegated access. Connect source repository; select static output containing only approved public files. Exclude prototypes, internal docs and test assets from production output. Preview deployment first; no live DNS changes until approval. Configure headers and redirects after verifying dependencies. Public host must not process patient submissions. Verify approved separate secure form endpoint and mailbox before enabling submission. Record rollback and DNS configuration privately.
## Performance
Measure image dimensions and sizes before conversion; preserve originals. Use responsive WebP derivatives where beneficial. Evaluate self-hosted fonts and remove unnecessary requests. No advertising trackers.
## Release evidence
Record browser/device, commit, date, test result and remediation in practice-controlled records. Do not claim compliance or accessibility conformance before assessment.
