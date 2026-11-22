import unittest
from escrow.machine import DepositEscrow, EscrowStatus
from escrow.settlement import split_deposit


class TestDepositEscrow(unittest.TestCase):
    def test_happy_path_release(self):
        e = DepositEscrow("e1", "G_TENANT", "G_LANDLORD", 500.0)
        e.fund()
        e.release()
        self.assertEqual(e.status, EscrowStatus.RELEASED)
        self.assertEqual(e.history, ["created", "funded", "released"])

    def test_dispute_then_refund(self):
        e = DepositEscrow("e2", "G_TENANT", "G_LANDLORD", 250.0)
        e.fund()
        e.raise_dispute()
        e.refund()
        self.assertEqual(e.status, EscrowStatus.REFUNDED)

    def test_invalid_transition_raises(self):
        e = DepositEscrow("e3", "G_TENANT", "G_LANDLORD", 100.0)
        with self.assertRaises(RuntimeError):
            e.release()

    def test_split_deposit(self):
        out = split_deposit(500.0, 125.5)
        self.assertEqual(out["landlord_xlm"], 125.5)
        self.assertEqual(out["tenant_xlm"], 374.5)


if __name__ == "__main__":
    unittest.main()
