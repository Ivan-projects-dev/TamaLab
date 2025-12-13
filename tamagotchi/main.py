from __future__ import annotations

from tamagotchi import config
from tamagotchi.models.pet import Pet
from tamagotchi.engine.game import GameEngine
from tamagotchi.utils.ui import render_status, render_help
from tamagotchi.utils.validators import normalize_command


def run() -> None:
    """Run the CLI Tamagotchi game loop."""
    pet = Pet(name=config.DEFAULT_NAME)
    engine = GameEngine(pet=pet)

    print("Welcome to TamaLab (CLI)!")
    print("Type 'help' to see commands.\n")

    while True:
        if not pet.is_alive():
            print("\nYour pet is not alive anymore. Game over.")
            break

        cmd = normalize_command(input("\n> "))

        if cmd in ("quit", "exit", "q"):
            print("Bye!")
            break

        if cmd in ("help", "h", "?"):
            print("\n" + render_help())
            continue

        if cmd in ("status", "stats"):
            print("\n" + render_status(pet))
            continue

        if cmd in ("next", "tick", "wait"):
            engine.tick()
            print("Time passed.")
            continue

        # Basic actions (your scope)
        ok, msg = engine.do_action(cmd)
        print(msg)
