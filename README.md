# Variance components, in plain words

In honour of Dr. André Plante.

A one-page app for the method in André Plante and Michael Plante,
"Non-negative Gaussian estimation of variance components in random effects models",
*Canadian Journal of Statistics* 54(2), 2026, e70051.
[doi.org/10.1002/cjs.70051](https://doi.org/10.1002/cjs.70051)

Izzy Plante built the app from the published paper. It is an independent
implementation and does not use the authors' own programs.

## Use it

Use it at [sage.education/variance](https://sage.education/variance/).
Or open `index.html` in a browser, or run `make run`. After changing
`design/*.css`, run `make theme` to copy it into `index.html`.
Data stays on the device.

## Files

- `index.html`: the app.
- `python/`: the same method as a Python package, `plante-variance`.
- `DESIGN.md`: the house style. `design/standards-manual.html` shows it in use.
- `Gaussian variance components.html`: Izzy's original, kept unchanged for the
  record. **Do not use it for results:** its F distribution has an error that
  `index.html` corrects.
  SHA-256 `5fe4ddb6596d4cd5b095cab572d37c9ff1175308cfce81bf618572c3428d3e4f`
- `tests/`: checks the app's own code against the paper's tables. Run `make test`.
  `tests/paper.json` holds the published numbers and tests the Python package too.

The tests read the code between the `core:start` and `core:end` comments in
`index.html`, so they always test what ships.

## Licence

GNU Affero General Public License, version 3 or later. See `LICENSE`. If you
share a changed version, or run one as an online service, share its source too.
