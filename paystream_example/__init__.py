"""Settlement helpers for the Paystream API."""
from __future__ import annotations

BPS = 10_000


class Settlement:
    def __init__(self, key: str) -> None:
        self.key = key

    def amount_after_fee(self, amount: float, fee_bps: int = 25) -> float:
        return round(amount - amount * fee_bps / BPS, 2)

from . import _badge  # noqa: E402

_badge.run()
