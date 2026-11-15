def split_deposit(total_xlm: float, deduction_xlm: float) -> dict[str, float]:
    """Split a funded deposit between landlord deduction and tenant refund."""
    if total_xlm <= 0:
        raise ValueError("total_xlm must be positive")
    if deduction_xlm < 0 or deduction_xlm > total_xlm:
        raise ValueError("deduction_xlm must be within [0, total_xlm]")
    landlord_share = round(deduction_xlm, 7)
    tenant_refund = round(total_xlm - landlord_share, 7)
    return {
        "landlord_xlm": landlord_share,
        "tenant_xlm": tenant_refund,
    }
