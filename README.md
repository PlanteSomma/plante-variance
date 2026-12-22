# Variance components, in plain words

A one-page app for the method in André Plante and Michael Plante,
"Non-negative Gaussian estimation of variance components in random effects models",
*Canadian Journal of Statistics* 54(2), 2026, e70051.
[doi.org/10.1002/cjs.70051](https://doi.org/10.1002/cjs.70051)

Izzy Plante built the app from the published paper. It is an independent
implementation and does not use the authors' own programs.

## Use it

Open `index.html` in a browser, or run `make run`. There is no build step.
Data stays on the device.

## Files

- `index.html`: the app.
- `Gaussian variance components.html`: Izzy's original, kept unchanged.
  SHA-256 `5fe4ddb6596d4cd5b095cab572d37c9ff1175308cfce81bf618572c3428d3e4f`
- `tests/`: checks the app's own code against the paper's tables. Run `make test`.

The tests read the code between the `core:start` and `core:end` comments in
`index.html`, so they always test what ships.
