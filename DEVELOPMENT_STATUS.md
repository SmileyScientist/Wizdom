# Development status — Alpha v0.1

## Baseline and changes
Original six files supplied by owner: index.html, main.py, style.css, README.md, LICENSE, .gitignore. License and gitignore retained unchanged. Replaced obsolete PyScript tags and inline JS-to-Python invocation with pinned PyScript 2024.11.1, a Python event proxy and a stable DOM root. Added pure Python engine, chapter content, config, tests and documentation.

## Implemented
- Hall with one playable chapter and two future skill doors.
- Four scenarios, feedback, score, mastery, replay.
- Prerequisite graph: prioritization + time estimation -> time management.
- Local browser storage of mastered implemented skills, with session-only fallback.
- Responsive provisional theme, focus management and native buttons.

## Verification
Five engine unit tests pass locally; Python source compiles. Browser runtime, CDN availability, GitHub Pages deployment, assistive technology and mobile behavior have not been tested in a live browser. Review on feature/alpha-v0.1 before merging.

## Next milestones
1. Serve locally and verify chapter entry, choices, feedback, replay and reload persistence on desktop and mobile. Verify the pinned CDN release loads.
2. Add time estimation chapter and generalize engine to accept arbitrary chapter definitions; current Run is specific to prioritization.
3. Implement time management and verify real prerequisite unlocking across chapters.
4. Expand Chapter 1 with a resource-budget mechanic and test with players across age groups.
5. Add browser integration tests, accessible error/loading states, and a content schema validator.
6. Design scalable themed corridors and finalize visual identity.

## Known limits
Only mastery is persisted, not in-progress answers. Progress is device/browser-specific. CDN and internet access are required. No backend or account system. Scores and scenario content are provisional and not validated. Future skill doors are informational only.
