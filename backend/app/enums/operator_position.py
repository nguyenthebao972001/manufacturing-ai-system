from enum import Enum


class OperatorPosition(
    str,
    Enum,
):
    OPERATOR = "OPERATOR"
    SUPERVISOR = "SUPERVISOR"
    TECHNICIAN = "TECHNICIAN"
    ENGINEER = "ENGINEER"
    MANAGER = "MANAGER"