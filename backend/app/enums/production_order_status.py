from enum import Enum


class ProductionOrderStatus(
    str,
    Enum,
):
    PENDING = "PENDING"
    RUNNING = "RUNNING"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"