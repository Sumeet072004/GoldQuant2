"""
Decimal Contract Layer for GoldQuant Data Engine.
Implements §7 of Revision 23:
- L1 Text Grammar
- L2 Decimal Object Canonical Form
- L4 Price Domain
- Wire conversions (scale 10^5, integer arithmetic only)
"""

import re
from decimal import Decimal
from goldquant.data.exceptions import (
    FieldTypeError,
    DecimalGrammarError,
    DecimalNonCanonicalError,
    DecimalPrecisionLossError,
    NonFinitePriceError,
    InvalidPriceBoundsError,
)

# Canonical text grammar: 1 to 6 digits int-part, optional dot with 1 to 5 digits ending in non-zero.
# Unsigned, no leading zero (except "0"), no trailing zeros after dot.
_PRICE_TEXT_REGEX = re.compile(r"^(?:0|[1-9]\d{0,5})(?:\.\d{0,4}[1-9])?$")

WIRE_SCALE = 100000
MAX_PRICE_DECIMAL = Decimal("100000")


def parse_price_text(s: str) -> Decimal:
    """L1: Canonical text grammar parser."""
    if type(s) is not str:
        raise FieldTypeError("Price text must be str")
    if not _PRICE_TEXT_REGEX.match(s):
        raise DecimalGrammarError(f"Price string '{s}' violates canonical grammar")
    d = Decimal(s)
    check_decimal_object(d)
    return d


def check_decimal_object(d: Decimal) -> Decimal:
    """L2: Decimal object canonical form verification."""
    if type(d) is not Decimal:
        raise FieldTypeError(f"Expected Decimal, got {type(d).__name__}")
    if not d.is_finite():
        raise NonFinitePriceError("Price must be finite (not NaN or Infinity)")

    sign, digits, exp = d.as_tuple()
    if sign == 1 and d.is_zero():
        raise DecimalNonCanonicalError("Negative zero is non-canonical")
    if exp > 0:
        raise DecimalNonCanonicalError("Positive exponent is non-canonical")
    if exp < -5:
        raise DecimalPrecisionLossError("Scale exceeds 5 fractional digits")
    if exp < 0 and digits and digits[-1] == 0:
        raise DecimalNonCanonicalError("Trailing fractional zeros are non-canonical")
    if len(digits) > 11:
        raise DecimalNonCanonicalError("Precision exceeds 11 digits")
    return d


def check_price_domain(d: Decimal) -> Decimal:
    """L4: Price domain boundary checks: 0 < price <= 100000."""
    if d <= Decimal("0") or d > MAX_PRICE_DECIMAL:
        raise InvalidPriceBoundsError(f"Price {d} outside valid domain (0, 100000]")
    return d


def price_to_wire(d: Decimal) -> int:
    """Wire conversion: Decimal -> int wire units (integer arithmetic only)."""
    check_decimal_object(d)
    check_price_domain(d)
    sign, digits, exp = d.as_tuple()
    n = int("".join(map(str, digits)))
    return n * 10 ** (5 + exp)


def wire_to_price(w: int) -> Decimal:
    """Wire conversion: int wire units -> canonical Decimal."""
    if type(w) is not int or type(w) is bool:
        raise FieldTypeError(f"Wire price must be exact int, got {type(w).__name__}")
    if not (1 <= w <= 10_000_000_000):
        raise InvalidPriceBoundsError(f"Wire price {w} outside [1, 10000000000]")
    ip, fp = divmod(w, WIRE_SCALE)
    text = str(ip) + ("." + format(fp, "05d").rstrip("0") if fp else "")
    return parse_price_text(text)
