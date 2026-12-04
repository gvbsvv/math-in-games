# Episode 1: publishing kit

Status: title and thumbnail approved 2026-12-04. Demo and code on GitHub. Still TODO: chapters (after recording).

## Title
| Title | Chars | Lint | Note |
|---|---|---|---|
| **How Game Enemies Think (It's 4 States)** (chosen) | 38 | 100 | Fits the mobile feed. The number gives a clear promise, and "think" is a word teens use. |
| Your Game's Enemy Has Only 4 Thoughts | 37 | 100 | More playful, but it drops "states", the search word. |
| I Built a Game Guard With 4 Rules. Can It Catch Me? | 51 | 98 | A question, like the research suggests, but mobile cuts it at "Can..." |

The research suggested "How does a game enemy decide what to do?" (score 94). It scored lower only because it has no number. Keep it as the on-screen question in Scene 1.

## Thumbnail brief
- **Text (3 words max, different from the title):** `IT SEES YOU`
- **Image:** a close-up crop of the demo grid. Show the guard, its shaded sight diamond, and the player right at the edge of the diamond, with a big "!" over the guard. Use the original demo art only.
- **Contrast:** use a dark background. Make the diamond bright and saturated, and put the text in white with a heavy outline on the side away from the guard. Check it at 168×94 px (feed size). If "IT SEES YOU" can't be read at that size, use `SPOTTED!` instead.
- **Face:** optional. If you show yourself, use a "caught" expression looking toward the guard.

## Description
```
How does enemy AI in games decide to patrol, chase or give up? It's a state machine: 4 states and a few rules. We build a guard in Python, break it on purpose, and prove it works with tests.

▶ Play against the guard in your browser: https://gvbsvv.github.io/math-in-games/episodes/ep01-enemy-brain/demo/
💻 Code (Python + tests, free, no API key): https://github.com/gvbsvv/math-in-games

Chapters
TODO: write these from the final edit's transcript (/yt-chapters). Times aren't known until it's recorded.

What's in this video:
- The 4 states (patrol, chase, search, caught) and the arrows between them: a directed graph
- How the guard "sees": Manhattan distance, counting grid steps like city blocks
- One small function per state, and the game loop that runs them
- A real bug from building it, and a break-it-on-purpose bug where the guard never stops searching
- 8 tests that catch the bug without watching the game

For: anyone who games and wonders how it works. No maths beyond adding and subtracting.
Part of "The Math Inside Your Games". Next episode: pathfinding (how the guard finds you around walls).
```

## Tags (disambiguation only)
```
enemy ai, game ai, state machine, finite state machine, fsm, game dev, python game, manhattan distance, game loop, stealth game ai, npc ai, how game ai works
```

## Query test
| Query this video should win | In title | In first 2 lines |
|---|---|---|
| how does enemy ai work in games | "game enemies" | "enemy AI in games" |
| game enemy state machine | "game enemies", "states" | "state machine" |
| finite state machine python game | "states" | "state machine", "Python" |

## Before you upload
- [ ] Run `npm run test`: 8 passed, both parity lines ok (last checked 2026-12-04)
- [x] Demo hosted on GitHub Pages: https://gvbsvv.github.io/math-in-games/episodes/ep01-enemy-brain/demo/
- [x] Code on GitHub: https://github.com/gvbsvv/math-in-games
- [ ] Chapters from the final transcript
- [ ] Pinned comment, e.g. "What's the dumbest thing you've seen a game enemy do? 👇" (this sets up the "staring at a wall" line in Scene 7)
