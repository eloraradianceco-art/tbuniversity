# Build notes (for maintainers)
- The original build folder was lost; the published course pages are the source of truth.
- New degree shell: write `tools/specs/<slug>.py`, run `python3 tools/build_shell.py tools/specs/<slug>.py` from the repo root, add a README line.
- Lessons live in each page's `const LESSONS = {...}` (code -> {min, html, quiz:[{q,o,c,e}]}).
- Read-aloud block is marked `<!--tbu-tts v1-->` before `</body>` in every lesson-capable page.
- 2026-12-05: cybersecurity-degree shell built (24 courses, 96 terms, 24 quiz questions). NO LESSONS YET.
  Rules for its lessons: defensive and authorized-testing only; concepts, not working exploit code, malware or step-by-step attack instructions against real targets; labs only on the student's own machines or legal practice ranges.
- Still queued: CLEP/DSST depth upgrade of earlier degrees (History, English, Mathematics, Psychology, Business Administration).
