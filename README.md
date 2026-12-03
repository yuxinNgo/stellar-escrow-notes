# stellar-escrow-notes

A lightweight Python simulator for rental deposit escrow lifecycles modeled after Stellar workflows.

## Features
- Explicit state transitions: `created -> funded -> released/refunded` (with optional `disputed` state)
- Stroops-precision (7 decimal places) partial deduction settlement helper
- Unit test suite using standard library `unittest`

## Run tests
```bash
python -m unittest discover -s tests
```
