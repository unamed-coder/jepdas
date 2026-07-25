from __future__ import annotations
from dataclasses import dataclass, field
import datetime
import os
import platform
from pathlib import Path

from typing import List, Optional, Self

BASE_DIR = Path(__file__).parent.parent.parent


@dataclass(frozen=True)
class Quantity:
    """
    A simple quantity with a numerical value and an optional unit.

    Support addition and substraction as well as unary positive and negative operations, requiring the units on both sides of the operation to be consistent. Values of zero are regarded as unit-independent.

    Args & attributes:
        value: The numerical magnitude.
        unit: The unit symbol.
        unit_alias: The unit alias.

    Examples:
    >>> a = Quantity("13", "USD", "$")
    >>> b = Quantity("4.5", "USD", "$")
    >>> c = a + b
    >>> c.value, c.unit
    (17.5, 'USD')
    >>> c
    17.5USD
    >>> -c
    -17.5USD
    """

    value: float  # FIXME: precision issue due to IEEE 754
    unit: Optional[str] = None
    unit_alias: Optional[str] = None

    def __add__(self, other: Quantity) -> Quantity:
        """
        Add another Quantity to this one.

        Args:
            other: The quantity to add.
        """
        if not isinstance(other, Quantity):
            return NotImplemented

        # Zero is unit-agnostic; no unit check required.
        if self.value == 0:
            return other
        elif other.value == 0:
            return self

        if self.unit != other.unit:
            raise ValueError("cannot add quantity with different unit")

        return Quantity(self.value + other.value, self.unit, self.unit_alias)

    def __sub__(self, other: Quantity) -> Quantity:
        """
        Subtract another Quantity to this one.

        Args:
            other: The quantity to subtract
        """
        if not isinstance(other, Quantity):
            return NotImplemented

        # Zero is unit-agnostic; no unit check required.
        if self.value == 0:
            return -other
        elif other.value == 0:
            return self

        if self.unit != other.unit:
            raise ValueError("cannot subtract quantity with different unit")

        return Quantity(self.value - other.value, self.unit, self.unit_alias)

    def __pos__(self) -> Self:
        """
        Return the quantity unchanged.
        """
        return self

    def __neg__(self) -> Self:
        """
        Return the additive inverse of the quantity.
        """
        return self.__class__(-self.value, self.unit, self.unit_alias)

    def __repr__(self) -> str:
        """
        Return an unambiguous string representation of the quantity.
        """
        if self.unit_alias:
            return f"{self.value}{self.unit_alias}"
        else:
            return f"{self.value}"


@dataclass
class Fee:
    """
    Single fee item.

    Include the meter reading interval, unit price, current period amount, and total receivables.
    All monetary fields share the same currency unit.
    """

    name: str
    interval_start: datetime.date
    interval_end: datetime.date
    reading_start: Quantity
    reading_end: Quantity
    unit_price: Quantity
    past_arrears: Quantity = field(default_factory=lambda: Quantity(0))

    reading_diff: Quantity = field(init=False)
    current_amount: Quantity = field(init=False)
    amount_due: Quantity = field(init=False)

    def __post_init__(self) -> None:
        self.reading_diff = self.reading_end - self.reading_start
        self.current_amount = Quantity(
            self.reading_diff.value * self.unit_price.value, self.unit_price.unit
        )
        self.amount_due = Quantity(
            self.current_amount.value + self.past_arrears.value,
            self.unit_price.unit,
        )


@dataclass
class Client:
    """
    Single client item.

    Include the name, unit number, fee items and total receivables.
    """

    name: str
    unit_number: str
    fees: List[Fee]
    total: float = field(init=False)

    def __post_init__(self):
        self.total = sum(fee.amount_due.value for fee in self.fees)


def get_font_asset(font_name, font_type=None):
    if font_type == "B":
        return BASE_DIR / "assets" / "fonts" / font_name / f"{font_name}-Bold.otf"
    elif font_type is None:
        return BASE_DIR / "assets" / "fonts" / font_name / f"{font_name}-Regular.otf"
    else:
        raise ValueError


def get_system_font(font_name):
    if platform.system() == "Windows":
        return Path(os.path.join(os.path.expandvars("%windir%"), "Fonts", font_name))
    else:
        raise NotImplementedError("Only Windows is supported")
