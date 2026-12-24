"""The paper's tables, from the same file that tests the web app."""

import json
from pathlib import Path

import numpy as np
import pytest

from plante_variance import one_way, one_way_summary, two_way, two_way_summary

CASES = json.loads((Path(__file__).parents[2] / "tests" / "paper.json").read_text())["cases"]
NAMES = {
    "oneway": {"lambda": "ratio"},
    "twoway": {
        "mu": "mean", "sigmaA": "a", "sigmaB": "b", "sigmaAB": "ab", "sigmaW": "within",
        "total": "total", "gammaM": "measurement", "rhoP": "share_a", "gammaR": "a_to_measurement",
    },
}
UNEVEN = {
    "A": [12.1, 11.8, 12.4, 11.9, 12.2],
    "B": [15.2, 14.8, 15.5],
    "C": [13.0, 12.7, 13.3, 12.9],
    "D": [12.0, 12.3, 11.7, 12.1, 11.9],
}
DYESTUFF = [
    [1545, 1440, 1440, 1520, 1580], [1540, 1555, 1490, 1560, 1495],
    [1595, 1550, 1605, 1510, 1560], [1445, 1440, 1595, 1465, 1545],
    [1595, 1630, 1515, 1635, 1625], [1520, 1455, 1450, 1480, 1445],
]


@pytest.mark.parametrize("case", CASES, ids=lambda c: c["name"])
def test_paper(case):
    i = case["input"]
    run = {"draws": 400_000, "seed": 1}
    if case["design"] == "oneway":
        r = one_way_summary(i["B"], i["W"], i["MB"], i["MW"], i["mean"], **run)
        assert r.ratio_direct == pytest.approx(case["ratio"][:2], rel=case["ratio"][2])
        assert r.ratio_classical == pytest.approx(case["classical"][:2], rel=case["classical"][2])
    else:
        r = two_way_summary(
            i["A"], i["B"], i["W"], i["MSA"], i["MSB"], i["MSAB"], i["MSW"], i["mean"], **run
        )
    for key, (median, low, high, rel) in case["expect"].items():
        e = r[NAMES[case["design"]][key]]
        if median is not None:
            assert e.median == pytest.approx(median, rel=rel), key
        assert (e.low, e.high) == pytest.approx((low, high), rel=rel), key


def test_raw_dyestuff_matches_its_summary():
    raw = one_way(DYESTUFF, seed=3)
    summary = one_way_summary(6, 5, 11271.5, 2451.25, 1527.5, seed=3)
    assert raw["between"].median == pytest.approx(summary["between"].median)


def test_unequal_groups():
    r = one_way(UNEVEN, draws=400_000, seed=2)
    assert r.ratio_direct == pytest.approx((7.257924, 469.1293), rel=1e-5)
    assert r["ratio"].median == pytest.approx(39.1712, rel=0.02)
    assert r["between"].median == pytest.approx(2.8405, rel=0.02)


def test_nothing_is_negative_and_shares_add_up():
    r = two_way_summary(4, 4, 2, 0.1, 0.1, 28.63, 32.25, seed=4)
    assert all((r.draws[k] >= 0).all() for k in ("a", "b", "ab", "within"))
    assert np.allclose(sum(r.draws[f"share_{k}"] for k in ("a", "b", "ab", "within")), 1)


def test_two_way_from_measurements():
    a = np.repeat(["c1", "c2", "c3"], 4)
    b = np.tile(np.repeat(["Ana", "Ben"], 2), 3)
    y = [10.2, 10.6, 12.1, 11.8, 13.2, 13.6, 15.0, 15.4, 11.0, 11.3, 12.4, 12.1]
    r = two_way(a, b, y, tolerance=(5, 20), seed=5)
    assert r["mean"].median == pytest.approx(np.mean(y), rel=0.01)
    assert r["share_a"].median == pytest.approx(0.567, rel=0.03)  # the web app's answer
    assert "capability" in str(r)


@pytest.mark.parametrize(
    "call",
    [
        lambda: one_way([[1, 2], [3]]),
        lambda: one_way([[1, 2]]),
        lambda: one_way([[1, 2], [3, float("nan")]]),
        lambda: one_way([[1, 1], [2, 2]]),
        lambda: two_way(["a", "a", "b"], ["x", "y", "x"], [1, 2, 3]),
        lambda: one_way([[1, 2], [3, 5]], level=95),
    ],
)
def test_bad_input_is_refused(call):
    with pytest.raises(ValueError):
        call()
