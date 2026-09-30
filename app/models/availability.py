from enum import Enum


class Availability(str, Enum):
    AVAILABLE = "available"
    RENTED = "rented"