# Development status — interactive alpha v0.2

The quiz UI has been replaced by a clickable illustrated room, action-based time/energy/health mechanics, guild deadline, friend commitment and a short guardian feedback line. Original quiz engine and tests are retained as legacy code, not used by the new UI. The new Day engine is pure Python. Progress uses a new local storage key because mastery criteria changed.

The day lasts six simulated hours (08:00–14:00); each action advances the clock. The guild spell requires two work actions by noon. Mastery requires delivery, a friend check-in, health >=6 and energy >=3 at day end. These are provisional game balance decisions, not educational assessments.

Original SVG room artwork is embedded in the browser adapter. No external art assets or audio yet. Browser and mobile testing pending. Five new engine tests included; not yet run in CI.

Preview: https://smileyscientist.github.io/Wizdom/preview/

Next: playtest and tune, add animations/audio, expand the hall and time estimation.
