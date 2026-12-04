# The Math Inside Your Games (project notes for Claude Code)

A YouTube series: each episode takes one game mechanic kids already know and shows the math or AI behind it.
Audience: teens who game (high school and early college). Fast, visual, one idea per episode.
Sister project: C:\tutorials\agent-lab (set aside for now; do not modify it from here).

## Format of every episode
Hook with the demo (about 15 s), explain the idea, build it, break it on purpose, verify with tests.

## Rules
- Code on screen is real, tested Python in episodes/epNN-*/ with `# [start:name]` / `# [end:name]` markers. Never invent code that was not run.
- Output shown in videos is captured from real runs (episodes/epNN-*/captured/).
- Browser demos (demo/) are JavaScript copies of the Python logic; check_parity.js must prove they match the captured output.
- Original games and visuals only. No footage, art, logos or recreations of real games. Talk about genres, not "Game X uses this code", unless there is a source.
- Narration is written by Claude and reviewed by the author: plain words, about 50 words per scene. Introduce any jargon in plain words first.
- Run `npm run test` before any recording.

## Planned episodes
1 Enemy brain (state machines) | 2 Pathfinding (BFS, A*) | 3 Loot drop odds (probability, expected value) |
4 Ranked matchmaking (Elo) | 5 Endless worlds (procedural generation) | 6 Jumps (gravity, parabolas) |
7 Hit detection (vectors) | 8 3D on a flat screen (matrices) | 9 AI that learns to play (reinforcement learning) |
10 Game balance (optimization, statistics)

## Layout
episodes/epNN-name/ (code .py, tests/, break/, captured/, demo/, narration.md)  research/ (YouTube research notes)
