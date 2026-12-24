# plante-variance

> **Trial version, under review.** The results match the paper's tables that we
> checked, but an outside statistician is still reviewing the method and the
> wording. Please wait for 0.1.0 before you rely on it for published work.

```sh
pip install plante-variance
```

Try the same method in your browser: [sage.education/variance](https://sage.education/variance/).

Where does the variation in your measurements come from, and how sure can you be?

This package estimates variance components that are never negative, with a
range that shows how precise each estimate is. It follows André Plante and
Michael Plante, "Non-negative Gaussian estimation of variance components in
random effects models", *Canadian Journal of Statistics* 54(2), 2026, e70051,
[doi.org/10.1002/cjs.70051](https://doi.org/10.1002/cjs.70051).

In honour of Dr. André Plante.

## Groups

```python
from plante_variance import one_way

result = one_way({
    "Batch1": [12.1, 11.8, 12.4, 11.9, 12.2],
    "Batch2": [15.2, 14.8, 15.5],
    "Batch3": [13.0, 12.7, 13.3, 12.9],
})
print(result)
result["share_between"].median   # the groups' share of the variance
result["between"].low, result["between"].high
```

Groups may differ in size. At least two need two or more values.

## The same things, measured by different people

```python
from plante_variance import two_way

result = two_way(parts, people, values, tolerance=(20, 60))
print(result)
```

Pass three equal-length sequences. Every person must measure every part the
same number of times, at least twice.

## From an analysis of variance table

```python
from plante_variance import one_way_summary, two_way_summary

one_way_summary(groups=6, repeats=5, ms_between=11271.5, ms_within=2451.25, mean=1527.5)
two_way_summary(a=10, b=3, repeats=3, ms_a=437.328, ms_b=19.633, ms_ab=2.695, ms_within=0.51111)
```

## Good to know

- `level`, `draws` and `seed` set the range width, the number of simulated
  answers and repeatability.
- `result.draws` holds every simulated answer as NumPy arrays, so you can
  study any function of the components.
- Ranges are margins of error in the paper's sense. They show precision for
  your data and are not confidence intervals.
- The method assumes normally distributed measurements.
- For the mean with unequal groups, the paper's Proposition 5 prints
  σ²B/B + σ²W/W₊. This package uses the exact variance of the weighted mean.
- `capability` follows the paper's Table 4, which uses the measurement
  variance. Many other sources use the process variance.

This is an independent implementation, not the authors' own program. Its tests
compare it with the paper's Tables 2, 3 and 5.

Licence: AGPL-3.0-or-later.
