// Proves the browser guard (enemy.js) behaves exactly like the Python code:
// replays the demo and compares with the real Python output saved in captured/.
const fs = require("fs");
const path = require("path");
const Enemy = require("./enemy.js");

function check(buggy, file) {
  const g = Enemy.newGame(buggy);
  for (const p of Enemy.DEMO_PATH) {
    if (Enemy.tick(g, p) === "caught") break;
  }
  const js = [...g.log, `result: ${g.state}`];
  const py = fs.readFileSync(path.join(__dirname, "..", "captured", file), "utf8")
    .split(/\r?\n/).filter(Boolean);
  const i = js.findIndex((line, k) => line !== py[k]);
  if (i !== -1 || js.length !== py.length) {
    console.error(`parity FAILED (${file}) at line ${i + 1}\n  python: ${py[i]}\n  js:     ${js[i]}`);
    process.exit(1);
  }
  console.log(`parity ok: browser ${buggy ? "buggy " : ""}guard matches Python on all ${py.length} lines`);
}

check(false, "demo_run.txt");          // enemy.py
check(true, "demo_run_buggy.txt");     // break/enemy_broken.py
