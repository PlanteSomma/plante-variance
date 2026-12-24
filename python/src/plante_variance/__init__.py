"""Non-negative Gaussian estimation of variance components.

After A. Plante and M. Plante (2026), Canadian Journal of Statistics 54(2), e70051.
"""

from ._core import Estimate, Result, one_way, one_way_summary, two_way, two_way_summary

__all__ = ["Estimate", "Result", "one_way", "one_way_summary", "two_way", "two_way_summary"]
__version__ = "0.1.0rc1"
