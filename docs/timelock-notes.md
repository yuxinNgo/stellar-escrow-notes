# Timelock Design Notes

- Use `max_ledger` / `time_bounds` on Soroban or classic Stellar pre-authorized transactions.
- Keep dispute evidence hashed (SHA-256) off-chain and reference the digest in memo/contract state.
- Ensure refund paths cannot deadlock if one party becomes unresponsive.
