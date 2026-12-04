// JavaScript copy of enemy.py, so the guard can run in a browser.
// check_parity.js proves it gives exactly the same log as the Python version.
(function (root) {
  const SIGHT = 3;
  const SEARCH_TICKS = 3;
  const ROUTE = [[1, 1], [6, 1], [6, 5], [1, 5]];
  const GRAPH = {
    patrol: ["chase", "caught"],
    chase: ["search", "caught"],
    search: ["chase", "patrol", "caught"],
    caught: [],
  };

  const same = (a, b) => a[0] === b[0] && a[1] === b[1];
  const distance = (a, b) => Math.abs(a[0] - b[0]) + Math.abs(a[1] - b[1]);
  function stepToward(pos, target) {
    let [x, y] = pos;
    const [tx, ty] = target;
    if (x !== tx) x += tx > x ? 1 : -1;
    else if (y !== ty) y += ty > y ? 1 : -1;
    return [x, y];
  }
  const canSee = (g) => distance(g.pos, g.player) <= SIGHT;

  function patrol(g) {
    if (canSee(g)) { g.lastSeen = g.player; return "chase"; }
    const target = g.route[g.next];
    g.pos = stepToward(g.pos, target);
    if (same(g.pos, target)) g.next = (g.next + 1) % g.route.length;
    return "patrol";
  }
  function chase(g) {
    if (!canSee(g)) { g.timer = SEARCH_TICKS; return "search"; }
    g.lastSeen = g.player;
    g.pos = stepToward(g.pos, g.player);
    return same(g.pos, g.player) ? "caught" : "chase";
  }
  function search(g) {
    if (canSee(g)) { g.lastSeen = g.player; return "chase"; }
    if (!same(g.pos, g.lastSeen)) { g.pos = stepToward(g.pos, g.lastSeen); return "search"; }
    if (!g.buggy) g.timer -= 1; // the Break bug: a buggy guard never counts down
    return g.timer <= 0 ? "patrol" : "search";
  }
  const BRAIN = { patrol, chase, search };

  function newGame(buggy = false) {
    return { pos: [1, 1], route: ROUTE, next: 1, player: null, lastSeen: null,
             timer: 0, state: "patrol", tick: 0, buggy, log: [] };
  }

  const fmt = (p) => `(${p[0]}, ${p[1]})`;
  // One tick of the game loop, exactly like run() in enemy.py.
  function tick(g, player) {
    g.tick += 1;
    g.player = player;
    g.state = same(g.pos, player) ? "caught" : BRAIN[g.state](g);
    g.log.push(`tick ${String(g.tick).padStart(2)}: ${g.state.padEnd(6)} guard ${fmt(g.pos)}  player ${fmt(player)}`);
    return g.state;
  }

  const rep = (p, n) => Array.from({ length: n }, () => p);
  const DEMO_PATH = [
    ...rep([9, 4], 3),
    [8, 3], [7, 3], [6, 3],
    [8, 3], [9, 2], [9, 0],
    ...rep([9, 0], 8),
    [8, 0], [7, 0], [6, 0], ...rep([5, 0], 10),
  ];

  const api = { SIGHT, ROUTE, GRAPH, DEMO_PATH, distance, newGame, tick };
  if (typeof module !== "undefined") module.exports = api;
  else root.Enemy = api;
})(this);
