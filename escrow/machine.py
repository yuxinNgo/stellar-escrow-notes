from dataclasses import dataclass, field
from enum import Enum


class EscrowStatus(str, Enum):
    CREATED = "created"
    FUNDED = "funded"
    DISPUTED = "disputed"
    RELEASED = "released"
    REFUNDED = "refunded"


@dataclass
class DepositEscrow:
    escrow_id: str
    tenant: str
    landlord: str
    amount_xlm: float
    status: EscrowStatus = EscrowStatus.CREATED
    history: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        if self.amount_xlm <= 0:
            raise ValueError("Deposit amount must be positive")
        self.history.append(self.status.value)

    def fund(self) -> None:
        if self.status != EscrowStatus.CREATED:
            raise RuntimeError(f"Cannot fund escrow from {self.status.value}")
        self.status = EscrowStatus.FUNDED
        self.history.append(self.status.value)

    def raise_dispute(self) -> None:
        if self.status != EscrowStatus.FUNDED:
            raise RuntimeError(f"Cannot dispute escrow from {self.status.value}")
        self.status = EscrowStatus.DISPUTED
        self.history.append(self.status.value)

    def release(self) -> None:
        if self.status not in (EscrowStatus.FUNDED, EscrowStatus.DISPUTED):
            raise RuntimeError(f"Cannot release escrow from {self.status.value}")
        self.status = EscrowStatus.RELEASED
        self.history.append(self.status.value)

    def refund(self) -> None:
        if self.status not in (EscrowStatus.FUNDED, EscrowStatus.DISPUTED):
            raise RuntimeError(f"Cannot refund escrow from {self.status.value}")
        self.status = EscrowStatus.REFUNDED
        self.history.append(self.status.value)
