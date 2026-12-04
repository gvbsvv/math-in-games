# Episode 1: How does a game enemy decide what to do? (narration draft, for author review)

One idea: an enemy's brain is a state machine.
"Screen" says what to record. Demo page: open `demo/index.html` in a browser (add `?demo` to the address to autostart).
Every number below comes from a file in captured/.

---

## Scene 1: Hook and demo (about 15 s)
**Screen:** demo page with `?demo`, full run (captured/demo_run.txt)

This guard is on patrol. Watch what happens when I sneak up. It spots me. I run, and it searches the spot where it last saw me. Then it gives up and goes back to patrol. I get careless. Caught. No AI model. Just four states and a few rules.

*(Timing from the demo, 0.5 s a tick after a 1.5 s start: spotted at about 4.5 s (tick 6), gives up at about 7.5 s (tick 12), caught at about 16 s (tick 29). In this run the guard only chases for one tick before you escape, so the line says "I run" rather than "it chases".)*

---

## Scene 2: Series intro (about 15 s)
**Screen:** `series/title-card.html` (plays by itself after 1.5 s, about 15 s long; press Space to replay). Shows the series name, then the four topics named in the narration, then "Build it → Break it → Test it", then "Episode 1: Enemy brain". Uses the demo's colours, with no game footage or logos.
*(Author: this intro is only for Episode 1. In later episodes, swap it for one line: "This is The Math Inside Your Games, episode N.")*

Welcome to The Math Inside Your Games. Each episode takes one thing you already know from playing, like enemies, loot drops, ranked matchmaking or jumps, and shows the math hiding inside. We build it in real code, break it on purpose, then prove it works. Episode one: the enemy brain.

---

## Scene 3: The four states
**Screen:** demo page, the "brain" panel; code marker `graph`

A game enemy is always in exactly one state. Patrol: walk the route. Chase: run at the player. Search: check where you last saw them. Caught: game over. The arrows are the rules for switching. In math, this picture is called a directed graph.

---

## Scene 4: How the guard "sees"
**Screen:** demo page (shaded diamond around the guard); code marker `helpers`

How does the guard see you? Count grid steps: how far across, plus how far up or down. Three steps or fewer, and you're spotted. That's the shaded diamond around the guard. This is called Manhattan distance, because it's how you'd walk city blocks.

---

## Scene 5: One function per state
**Screen:** code marker `states`

*(Author: at tick 5 the player stands inside the diamond but isn't spotted until tick 6. That's because each state looks first and moves second, so the guard only notices on its next turn. Sharp viewers will spot this; the word "first" below covers it.)*

Each state is one small function. It looks at the world first, maybe moves the guard one step, then returns the next state. Patrol walks the square, unless it sees you. Chase steps toward you. Search walks to where it last saw you, waits three ticks, then gives up.

---

## Scene 6: The game loop
**Screen:** code marker `loop`

And this runs everything. Each tick: note where the player is, run the function for the guard's current state, and switch to whatever it returns. Then do it again, until you're caught. Game developers call this repeating part the game loop.

---

## Scene 7: A real bug I hit
**Screen:** code marker `states`, highlight the "spotted! remember where" line
**(Author: this really happened while building the episode, but the crash output was not saved. Show the code line only, not a fake error.)**

Confession: my first version crashed. If the guard spotted you and lost you on the very next tick, it had no idea where to search. It never wrote down where you were. The fix was one line: remember the spot the moment you're seen.

---

## Scene 8: Break it on purpose
**Screen:** demo page, tick "Buggy guard (never gives up)", press Play demo (captured/demo_run_buggy.txt)

Now let's break it on purpose. I delete one line: the countdown in search. Watch. The guard reaches the spot, and just stays there. Tick nine, ten, eleven, all the way to nineteen. Still searching. You've probably seen enemies like this, staring at a wall.

---

## Scene 9: Verify with tests
**Screen:** terminal, captured/tests_fail.txt then captured/tests_pass.txt

How do we catch that without watching? Tests. Does it patrol when you're far? Chase when you're close? Catch you if you stand still? Give up after searching? With the bug: two failed. Put the line back: eight passed. Now we know the guard works.

---

## Scene 10: Close
**Screen:** demo page, "Play yourself"

Lots of game enemies are built on this idea, usually with many more states. Try beating my guard yourself. Link below. Next time: what if there are walls in the way? How does the guard find you then? That's pathfinding.
