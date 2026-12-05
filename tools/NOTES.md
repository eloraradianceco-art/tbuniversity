# Build notes (for maintainers)
- The original build folder was lost; the published course pages are the source of truth.
- New degree shell: write `tools/specs/<slug>.py`, run `python3 tools/build_shell.py tools/specs/<slug>.py` from the repo root, add a README line.
- Lessons live in each page's `const LESSONS = {...}` (code -> {min, html, quiz:[{q,o,c,e}]}).
- Read-aloud block is marked `<!--tbu-tts v1-->` before `</body>` in every lesson-capable page.
- 2026-12-05: cybersecurity-degree COMPLETE: shell + 24 lessons (~79,800 words, 50 figures). Sources in tools/lessons/cybersecurity-degree/*.md and figs1-4.py; rebuild with `python3 tools/add_lessons.py cybersecurity-degree` (audits and syncs landing tag + README).
  Running case: Bayside Dental (Dr. Maya Ellis, Tom Reyes). Capstone project: Harbor Community Church.
  Verified by search: Security+ SY0-701 facts (90 questions, 90 min, 750/900; SY0-801 successor expected late 2026), OWASP Top 10:2025 categories. Other specifics written from memory and hedged.
  Rules for its lessons: defensive and authorized-testing only; concepts, not working exploit code, malware or step-by-step attack instructions against real targets; labs only on the student's own machines or legal practice ranges.
- Still queued: CLEP/DSST depth upgrade of earlier degrees (History, English, Mathematics, Psychology, Business Administration).
