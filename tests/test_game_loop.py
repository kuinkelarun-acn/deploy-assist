from hello_agent import run_game


def test_run_game_five_turns():
    # Run non-verbose to avoid clutter
    final = run_game(turns=5, verbose=False)
    assert final["turn"] == 5
    # starting health 10, lost 1 per turn
    assert final["health"] == 5
    # stick should be picked up on turn 3
    assert "stick" in final["inventory"]
