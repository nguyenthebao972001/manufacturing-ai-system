from enum import Enum


class OperatorStatus(
    str,
    Enum,
):
    ACTIVE = "ACTIVE"
    INACTIVE = "INACTIVE"
    ON_LEAVE = "ON_LEAVE"