import json
from escrow.machine import DepositEscrow


def to_json(escrow: DepositEscrow) -> str:
    return json.dumps({
        "escrow_id": escrow.escrow_id,
        "tenant": escrow.tenant,
        "landlord": escrow.landlord,
        "amount_xlm": escrow.amount_xlm,
        "status": escrow.status.value,
        "history": escrow.history,
    }, indent=2)
