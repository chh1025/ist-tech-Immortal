import gym
from gym import spaces

import numpy as np

from gym_wrapper import modelInputType, modelOutputType, ActionParser, ObsBuilder, RewardFn, DoneCondition, GymWrapper


class ImmortalRewardFn(RewardFn):
    def reset(self, obs: dict[str, np.ndarray]) -> None:
        pass

    def __call__(self, obs: dict[str, np.ndarray]) -> float:
        #Todo: Implement reward funcion. Refer to Discord Task3.
        return 0.0