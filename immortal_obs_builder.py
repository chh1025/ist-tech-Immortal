import gym
from gym import spaces

import numpy as np

from gym_wrapper import modelInputType, modelOutputType, ActionParser, ObsBuilder, RewardFn, DoneCondition, GymWrapper
from libimmortal.utils import colormap_to_ids_and_onehot, parse_observation

class ImmortalObsBuilder(ObsBuilder[np.ndarray]):
    def __init__(self, observation_space: spaces.Space):
        self._observation_space = 0 # Todo: fix obs space

    def __call__(self, obs: dict[str, np.ndarray]) -> np.ndarray:
        graphic_obs, vector_obs = parse_observation(obs)
        id_map, graphic_obs = colormap_to_ids_and_onehot(
            graphic_obs
        )  # one-hot encoded graphic observation
        
        
        custom_obs = np.zeros(12345) # Todo: implement cumtom_obs. Refer to Discord Task3.
        
        
        obs = np.concatenate((vector_obs, custom_obs))
        
        return obs

    def reset(self, obs: dict[str, np.ndarray]) -> np.ndarray:
        obs = # Todo: obs for reset call
        return obs

    @property
    def observation_space(self) -> spaces.Space:
        return self._observation_space