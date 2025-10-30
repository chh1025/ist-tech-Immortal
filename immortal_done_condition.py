import gym
from gym import spaces

import numpy as np

from gym_wrapper import modelInputType, modelOutputType, ActionParser, ObsBuilder, RewardFn, DoneCondition, GymWrapper


class ImmortalDoneCondition(DoneCondition):
    # What to modify? Hmm
    def __init__(self, max_steps: int):
        self._max_steps = max_steps
        self._current_steps = 0

    def __call__(self, obs: dict[str, np.ndarray]) -> bool:
        self._current_steps += 1
        return self._current_steps >= self._max_steps

    def reset(self) -> None:
        self._current_steps = 0