"""The method, in the order of the paper's Propositions 1 to 5."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from dataclasses import dataclass, field

import numpy as np
from scipy.stats import chi2, f

_TINY = 1e-300


@dataclass(frozen=True)
class Estimate:
    """The middle simulated answer, and the central range around it."""

    median: float
    low: float
    high: float


@dataclass
class Result:
    """Estimates by name. ``draws`` holds every simulated answer."""

    level: float
    draws: dict[str, np.ndarray] = field(repr=False)
    estimates: dict[str, Estimate]
    ratio_direct: tuple[float, float] | None = None
    ratio_classical: tuple[float, float] | None = None

    def __getitem__(self, name: str) -> Estimate:
        return self.estimates[name]

    def __str__(self) -> str:
        width = max(map(len, self.estimates))
        head = f"{'':{width}}  {'estimate':>12}  {f'{self.level:.0%} range':>27}"
        rows = [
            f"{name:{width}}  {e.median:12.5g}  {e.low:12.5g} to {e.high:<11.5g}"
            for name, e in self.estimates.items()
        ]
        return "\n".join([head, *rows])


def _result(draws: dict[str, np.ndarray], level: float, **extra) -> Result:
    tail = (1 - level) / 2
    estimates = {
        name: Estimate(*map(float, np.quantile(x, [0.5, tail, 1 - tail])))
        for name, x in draws.items()
    }
    return Result(level=level, draws=draws, estimates=estimates, **extra)


def _check_run(level: float, draws: int) -> None:
    if not 0 < level < 1:
        raise ValueError("level must lie between 0 and 1, such as 0.95")
    if draws < 1000:
        raise ValueError("draws must be at least 1000")


def _positive(**values: float) -> None:
    for name, value in values.items():
        if not (np.isfinite(value) and value > 0):
            raise ValueError(f"{name} must be a number above zero")


def _whole(**values: int) -> None:
    for name, value in values.items():
        if value != int(value) or value < 2:
            raise ValueError(f"{name} must be a whole number, 2 or more")


def _uniform(rng: np.random.Generator, n: int) -> np.ndarray:
    return np.maximum(rng.random(n), _TINY)


def _conditional(rng, ss: float, df: int, parent: np.ndarray, coefficient: float) -> np.ndarray:
    """Equations 6 and 8: a component drawn so that it cannot be negative."""
    limit = chi2.cdf(ss / parent, df)
    x = chi2.ppf(np.maximum(_uniform(rng, len(parent)) * limit, _TINY), df)
    return np.maximum((ss / np.maximum(x, _TINY) - parent) / coefficient, 0)


def _wald_mean_square(ratio: np.ndarray, sizes: np.ndarray, means: np.ndarray) -> np.ndarray:
    """Wald's reweighted mean square between groups, one value per ratio."""
    k = sizes / (1 + sizes * np.asarray(ratio)[..., None])
    centre = (k * means).sum(-1, keepdims=True) / k.sum(-1, keepdims=True)
    return (k * (means - centre) ** 2).sum(-1) / (len(sizes) - 1)


def _solve_ratio(target: np.ndarray, sizes: np.ndarray, means: np.ndarray) -> np.ndarray:
    """Find the ratio whose Wald mean square equals each target. It falls as the ratio rises."""
    target = np.atleast_1d(np.asarray(target, dtype=float))
    low, high = np.zeros_like(target), np.ones_like(target)
    for _ in range(200):
        short = _wald_mean_square(high, sizes, means) > target
        if not short.any():
            break
        high[short] *= 2
    for _ in range(60):
        middle = (low + high) / 2
        above = _wald_mean_square(middle, sizes, means) > target
        low, high = np.where(above, middle, low), np.where(above, high, middle)
    return (low + high) / 2


def _ratio_ranges(ms_between, ms_within, df_b, df_w, level, solve):
    """The range from Propositions 1 and 4, and the classical interval (nan, nan if empty)."""
    tail, v = (1 - level) / 2, ms_between / ms_within
    limit = f.cdf(v, df_b, df_w)
    points = f.ppf([(1 - tail) * limit, tail * limit, 1 - tail, tail], df_b, df_w)
    direct = tuple(float(solve(ms_within * x)) for x in points[:2])
    if points[3] > v:
        return direct, (float("nan"), float("nan"))
    lower = 0.0 if points[2] > v else float(solve(ms_within * points[2]))
    return direct, (lower, float(solve(ms_within * points[3])))


def _one_way_result(within, between, mean_variance, mean, rng, level, ranges) -> Result:
    total = within + between
    return _result(
        {
            "between": between,
            "within": within,
            "ratio": between / within,
            "total": total,
            "share_between": between / total,
            "mean": mean - np.sqrt(mean_variance) * rng.standard_normal(len(within)),
        },
        level,
        ratio_direct=ranges[0],
        ratio_classical=ranges[1],
    )


def one_way_summary(
    groups: int,
    repeats: int,
    ms_between: float,
    ms_within: float,
    mean: float = 0.0,
    *,
    level: float = 0.95,
    draws: int = 100_000,
    seed: int | None = None,
) -> Result:
    """Equal-sized groups, from an analysis of variance table (Propositions 1 and 2)."""
    _check_run(level, draws)
    _whole(groups=groups, repeats=repeats)
    _positive(ms_between=ms_between, ms_within=ms_within)
    rng = np.random.default_rng(seed)
    df_b, df_w = groups - 1, groups * (repeats - 1)
    within = df_w * ms_within / rng.chisquare(df_w, draws)
    between = _conditional(rng, df_b * ms_between, df_b, within, repeats)
    ranges = _ratio_ranges(
        ms_between, ms_within, df_b, df_w, level, lambda t: (ms_between / t - 1) / repeats
    )
    variance = between / groups + within / (groups * repeats)
    return _one_way_result(within, between, variance, mean, rng, level, ranges)


def one_way(
    groups: Mapping[object, Sequence[float]] | Sequence[Sequence[float]],
    *,
    level: float = 0.95,
    draws: int = 100_000,
    seed: int | None = None,
) -> Result:
    """Measurements in groups, of equal or unequal size.

    Equal sizes use Proposition 2. Unequal sizes use Propositions 4 and 5.
    """
    _check_run(level, draws)
    rows = groups.values() if isinstance(groups, Mapping) else groups
    data = [np.asarray(row, dtype=float).ravel() for row in rows]
    if len(data) < 2 or any(len(x) == 0 for x in data):
        raise ValueError("give at least two groups, none of them empty")
    if not all(np.isfinite(x).all() for x in data):
        raise ValueError("every measurement must be a finite number")
    if sum(len(x) > 1 for x in data) < 2:
        raise ValueError("at least two groups need two or more measurements")
    sizes = np.array([len(x) for x in data], dtype=float)
    means = np.array([x.mean() for x in data])
    n = sizes.sum()
    mean = float((sizes * means).sum() / n)
    df_b, df_w = len(data) - 1, int(n) - len(data)
    ms_between = float((sizes * (means - mean) ** 2).sum() / df_b)
    ms_within = float(sum(((x - x.mean()) ** 2).sum() for x in data) / df_w)
    _positive(**{"the variation between groups": ms_between})
    _positive(**{"the variation inside groups": ms_within})
    if (sizes == sizes[0]).all():
        return one_way_summary(
            len(data), int(sizes[0]), ms_between, ms_within, mean,
            level=level, draws=draws, seed=seed,
        )

    rng = np.random.default_rng(seed)

    def solve(target):
        return _solve_ratio(target, sizes, means).reshape(np.shape(target))

    limit = f.cdf(ms_between / ms_within, df_b, df_w)
    ratio = solve(ms_within * f.ppf(_uniform(rng, draws) * limit, df_b, df_w))
    within = df_w * ms_within / rng.chisquare(df_w, draws)
    between = ratio * within
    # The exact variance of the weighted mean. Proposition 5 prints between / B instead.
    variance = between * ((sizes / n) ** 2).sum() + within / n
    ranges = _ratio_ranges(ms_between, ms_within, df_b, df_w, level, solve)
    return _one_way_result(within, between, variance, mean, rng, level, ranges)


def two_way_summary(
    a: int,
    b: int,
    repeats: int,
    ms_a: float,
    ms_b: float,
    ms_ab: float,
    ms_within: float,
    mean: float = 0.0,
    *,
    tolerance: tuple[float, float] | None = None,
    k: float = 6.0,
    level: float = 0.95,
    draws: int = 100_000,
    seed: int | None = None,
) -> Result:
    """Two crossed factors, balanced, from an analysis of variance table (Proposition 3).

    For a measurement study, ``a`` counts the things measured and ``b`` the people or
    machines. ``tolerance`` is (lowest, highest) acceptable.
    """
    _check_run(level, draws)
    _whole(a=a, b=b, repeats=repeats)
    _positive(ms_a=ms_a, ms_b=ms_b, ms_ab=ms_ab, ms_within=ms_within, k=k)
    if tolerance is not None and not tolerance[1] > tolerance[0]:
        raise ValueError("tolerance must be (lowest, highest)")
    rng = np.random.default_rng(seed)
    df_a, df_b, df_w = a - 1, b - 1, a * b * (repeats - 1)
    df_ab = df_a * df_b
    within = df_w * ms_within / rng.chisquare(df_w, draws)
    ab = _conditional(rng, df_ab * ms_ab, df_ab, within, repeats)
    parent = within + repeats * ab
    var_a = _conditional(rng, df_a * ms_a, df_a, parent, b * repeats)
    var_b = _conditional(rng, df_b * ms_b, df_b, parent, a * repeats)
    measurement = var_b + ab + within
    total = var_a + measurement
    variance = var_a / a + var_b / b + ab / (a * b) + within / (a * b * repeats)
    out = {
        "a": var_a,
        "b": var_b,
        "ab": ab,
        "within": within,
        "total": total,
        "share_a": var_a / total,
        "share_b": var_b / total,
        "share_ab": ab / total,
        "share_within": within / total,
        "mean": mean - np.sqrt(variance) * rng.standard_normal(draws),
        "measurement": measurement,
        "share_measurement": measurement / total,
        "a_to_measurement": var_a / measurement,
        "signal_to_noise": np.sqrt(2 * var_a / measurement),
        "discrimination": 1 + 2 * var_a / measurement,
    }
    if tolerance is not None:
        out["precision_to_tolerance"] = k * np.sqrt(measurement) / (tolerance[1] - tolerance[0])
        out["capability"] = 1 / out["precision_to_tolerance"]
    return _result(out, level)


def two_way(
    a: Sequence[object],
    b: Sequence[object],
    values: Sequence[float],
    *,
    tolerance: tuple[float, float] | None = None,
    k: float = 6.0,
    level: float = 0.95,
    draws: int = 100_000,
    seed: int | None = None,
) -> Result:
    """Two crossed factors, balanced, from three equal-length sequences (Proposition 3)."""
    y = np.asarray(values, dtype=float)
    if not (y.ndim == 1 and len(a) == len(b) == len(y)):
        raise ValueError("a, b and values must have the same length")
    if not np.isfinite(y).all():
        raise ValueError("every measurement must be a finite number")
    _, ia = np.unique(np.asarray(a), return_inverse=True)
    _, ib = np.unique(np.asarray(b), return_inverse=True)
    na, nb = ia.max() + 1, ib.max() + 1
    if na < 2 or nb < 2:
        raise ValueError("each factor needs at least two levels")
    counts = np.zeros((na, nb), dtype=int)
    np.add.at(counts, (ia, ib), 1)
    repeats = int(counts[0, 0])
    if repeats < 2 or (counts != repeats).any():
        raise ValueError("every pair needs the same number of measurements, at least two")
    cells = np.zeros((na, nb))
    np.add.at(cells, (ia, ib), y)
    cells /= repeats
    mean = cells.mean()
    row, col = cells.mean(1), cells.mean(0)
    interaction = cells - row[:, None] - col[None, :] + mean
    return two_way_summary(
        int(na), int(nb), repeats,
        nb * repeats * ((row - mean) ** 2).sum() / (na - 1),
        na * repeats * ((col - mean) ** 2).sum() / (nb - 1),
        repeats * (interaction**2).sum() / ((na - 1) * (nb - 1)),
        ((y - cells[ia, ib]) ** 2).sum() / (na * nb * (repeats - 1)),
        float(mean),
        tolerance=tolerance, k=k, level=level, draws=draws, seed=seed,
    )
