from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Dict, Tuple, Optional

import numpy as np

from tamagotchi import config
from tamagotchi.models.pet import Pet
from tamagotchi.engine.rules import apply_tick


@dataclass
class GameEngine:
    """Main game engine controlling the pet and time progression."""

    pet: Pet
    logs: List[str] = field(default_factory=list)

    # Stores snapshots of pet.state over time (NumPy arrays).
    history: List[np.ndarray] = field(default_factory=list)

    def __post_init__(self) -> None:
        self._snapshot("Game started.")

    def _snapshot(self, message: Optional[str] = None) -> None:
        """Store current state in history and optionally add a log message."""
        self.history.append(self.pet.state.copy())
        if message:
            self.logs.append(message)

    def tick(self) -> None:
        """Advance game time by one tick."""
        apply_tick(self.pet)
        self._snapshot("Time passed.")

    def do_action(self, action_name: str) -> Tuple[bool, str]:
        """
        Apply a player action if it exists.
        Returns (success, message).
        """
        action_name = action_name.strip().lower()

        if action_name not in config.ACTIONS:
            return False, f"Unknown action: '{action_name}'. Type 'help' to see commands."

        delta = config.ACTIONS[action_name]
        self.pet.apply_delta(delta)
        self._snapshot(f"Action: {action_name}")
        return True, f"Done: {action_name}"

    def get_history_matrix(self) -> np.ndarray:
        """Return history as a matrix (ticks x stats)."""
        if not self.history:
            return np.zeros((0, 5), dtype=int)
        return np.vstack(self.history)
