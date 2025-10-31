"""Phase 1: Basic world state and game loop

This file implements a minimal world state and a game loop that runs for a fixed
number of turns. No LLM integration in this phase — just the structure.
"""
from typing import Dict, List


def create_world_state() -> Dict:
    """Return the initial world state."""
    return {
        "location": "village",
        "inventory": [],
        "health": 10,
        "turn": 0,
    }


def step(state: Dict) -> Dict:
    """Perform one deterministic step of the world.

    - increment turn
    - decrement health (small drift)
    - move location deterministically for demo
    - on turn 3, add a simple item to inventory
    """
    state["turn"] += 1
    # simple health decay to show change over time
    state["health"] = max(0, state["health"] - 1)
    # deterministic location progression for phase 1
    state["location"] = f"area_{state['turn']}"
    # gain a "stick" on turn 3 (demo of an inventory change)
    if state["turn"] == 3 and "stick" not in state["inventory"]:
        state["inventory"].append("stick")
    return state


def run_game(turns: int = 5, verbose: bool = True) -> Dict:
    """Run the game loop for `turns` iterations and return final state."""
    state = create_world_state()
    if verbose:
        print("Starting game (Phase 1):")
        print_state(state)

    for _ in range(turns):
        step(state)
        if verbose:
            print(f"After turn {state['turn']}: ")
            print_state(state)

    if verbose:
        print("Final state:")
        print_state(state)
    return state


def print_state(state: Dict) -> None:
    print(
        f"Turn: {state['turn']}, Location: {state['location']}, Health: {state['health']}, Inventory: {state['inventory']}"
    )


if __name__ == "__main__":
    run_game()
