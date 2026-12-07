import pygame
from circleshape import CircleShape
import constants

class Player(CircleShape):
    def __init__(self, x: float, y: float) -> None:
        super().__init__(x, y, constants.PLAYER_RADIUS)
        self.rotation = 0.0
