import importlib.util
import os
from pathlib import Path

# ENEMY_FILE lets the Break demo run these same tests against the buggy copy.
target = os.environ.get("ENEMY_FILE") or Path(__file__).resolve().parents[1] / "enemy.py"
spec = importlib.util.spec_from_file_location("enemy", target)
enemy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(enemy)


def test_patrols_when_player_is_far():
    state, g = enemy.run([(9, 6)] * 5)
    assert state == "patrol"
    assert g["pos"] == (6, 1)  # walked along the top of the route


def test_chases_when_player_is_close():
    state, _ = enemy.run([(3, 1)])
    assert state == "chase"


def test_catches_a_player_who_stands_still():
    state, g = enemy.run([(4, 1)] * 10)
    assert state == "caught"
    assert g["pos"] == (4, 1)


def test_searches_where_it_last_saw_you():
    state, g = enemy.run([(3, 1), (9, 6), (9, 6), (9, 6)])
    assert state == "search"
    assert g["pos"] == (3, 1)


def test_gives_up_and_goes_back_to_patrol():
    state, _ = enemy.run([(3, 1)] + [(9, 6)] * 10)
    assert state == "patrol"


def test_demo_story_ends_caught():
    state, g = enemy.run(enemy.DEMO_PATH)
    assert state == "caught"
    assert len(g["log"]) == 29


def test_every_state_can_reach_caught():
    for state in ["patrol", "chase", "search"]:
        assert "caught" in enemy.reachable(enemy.GRAPH, state)


def test_caught_is_the_end():
    assert enemy.reachable(enemy.GRAPH, "caught") == {"caught"}
