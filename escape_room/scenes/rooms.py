"""The rooms, in the order the players go through them."""
from .factory import FactoryRoom
from .room import WorkshopRoom
from .stable import StableRoom

ROOMS = [WorkshopRoom, FactoryRoom, StableRoom]
