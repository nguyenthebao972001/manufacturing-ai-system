from enum import Enum


class MachineType(str, Enum):
    CNC = "CNC"
    LASER = "LASER"
    ROBOT = "ROBOT"
    ASSEMBLY = "ASSEMBLY"
    PACKAGING = "PACKAGING"
    CONVEYOR = "CONVEYOR"
    OTHER = "OTHER"