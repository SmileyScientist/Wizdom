# Wizdom v0.5 — The Missing Thirteenth Page

## The core design problem
Alpha v0.4 has movement, NPCs, random spells and short-lived visual consequences. It does not yet provide durable choices, risk/reward, discovery or story momentum. Do not mistake extra spells or buildings for engaging gameplay.

## Experience promise
A smooth-illustrated magical village in which surprising spells change places and people, with mysteries and secrets arising from the changes. Life skills are embedded in the story, not taught via quizzes. No pixel art.

## Story hook
A wandering spellbook chooses the player. Its thirteenth page is missing. Villagers have contradictory memories of that page. The book's spells reveal clues, generate mischief and alter the village. Multiple endings should eventually be possible.

## Core loop
Explore → notice trouble/curiosity → open a spell page → target an object/person/place → see a meaningful magical transformation → experience NPC and world-state consequences → repair, exploit or escalate → uncover clues and new choices → repeat.

## Five-minute vertical slice (priority)
1. An on-screen magical incident within the first 20 seconds.
2. A tactile illustrated page flip and first spell within 40 seconds.
3. World-target casting (not a Help vs Mayhem choice menu). Spell, target and context determine outcome.
4. Visible environmental transformation and NPC reaction after first cast.
5. Persistent change with two follow-up possibilities: fix/escalate/exploit.
6. Discover an intriguing clue about the missing page, with a natural save/stop point.

## Systems
- Persist versioned world state: transformed objects, villager routines, clues, spell discoveries and story history.
- Data-driven spell × target interaction matrix, initially 3 spells × 5 reactive objects with at least 9 distinct outcomes.
- Story director selects among 2–3 authored branching variations using prerequisites, weights and anti-repeat history.
- NPC reactions must have observable consequences: changed movement, access, stock, dialogue, help or opposition. A hidden numerical trust counter alone is insufficient.
- Mystery clues must be discoverable without lucky random rolls. Secrets reward attention and experimentation.
- Juice: page flip, anticipation, cast effects, impactful camera/effects, environmental sound with mute, reduced-motion support.
- Player agency: welcome playful mayhem, allow repairs and reversibility, no simplistic morality meter.
- Healthy engagement: curiosity, agency, competence and relationships—not streaks, scarcity timers, shame, FOMO or paid loot boxes.

## Acceptance tests
- New player causes their first visible magical change within 60 seconds without text-heavy exposition.
- At least 3 unique cast combinations change village state through browser refresh.
- Two spell sequences produce different persistent world outcomes.
- An NPC visibly behaves differently after one consequence.
- One fair secret can be found through observation and experimentation.
- No dead-end story, and touch/keyboard/reduced-motion/mute all work.
- Save and reset work; reproducible seeded scenario tests and story solvability tests exist.

## Immediate engineering follow-up
Move the growing inline JavaScript into separate tested modules while keeping Canvas presentation. Add simple deterministic game-state tests and a browser smoke test to the deployment pipeline. Do not merge the active draft PR without review.

## Playtesting questions
After five minutes, ask what surprised the player, what consequence they noticed, and what they voluntarily wanted to do next. Prioritize voluntary second experiments and mystery curiosity rather than raw time-on-page.
