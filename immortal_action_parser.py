import gym
from gym import spaces

import numpy as np

from gym_wrapper import modelInputType, modelOutputType, ActionParser, ObsBuilder, RewardFn, DoneCondition, GymWrapper


class ImmortalActionParser(ActionParser[np.ndarray]):
    def __init__(self, action_space: spaces.Space):
        self._action_space = action_space

    def __call__(self, model_output: np.ndarray) -> np.ndarray:
        action = # Todo: convert model_output(one-hot vector with lenght ?45?) to proper format action for env
        return action

    @property
    def action_space(self) -> spaces.Space:
        return self._action_space