// Runs the code between the core:start / core:end comments in an app page.
import { readFileSync } from "node:fs";

const NAMES = [
  "fCDF", "fQuantile", "chi2CDF", "chi2QuantileFast", "chi2QuantileRobust",
  "setSeed", "randU", "parseOneRaw", "computeOneRaw", "parseTwoRaw", "oneFromSummary",
  "twoFromSummary", "ratioInfo", "makeOneDefs", "makeTwoDefs", "makeSampler", "computeStats", "histInfo",
  "pilesAtZero", "restOf", "mainSource",
];

export function loadCore(extra = []) {
  const html = readFileSync(new URL("../index.html", import.meta.url), "utf8");
  const blocks = [...html.matchAll(/\/\* core:start \*\/([\s\S]*?)\/\* core:end \*\//g)].map((m) => m[1]);
  if (!blocks.length) throw new Error("No core blocks found in index.html");
  return new Function(blocks.join("\n") + "\nreturn {" + [...NAMES, ...extra].join(",") + "};")();
}

// Runs N draws and returns {key: stats} for every quantity the app reports.
export function simulate(core, p, { N = 200000, seed = 20261221, level = 0.95, tol = null } = {}) {
  core.setSeed(seed);
  const defs = p.design === "oneway" ? core.makeOneDefs(p) : core.makeTwoDefs(p, tol);
  const draw = core.makeSampler(p, tol);
  const stores = defs.map(() => new Float64Array(N));
  for (let i = 0; i < N; i++) draw().forEach((v, j) => (stores[j][i] = v));
  return Object.fromEntries(defs.map((d, j) => {
    const st = core.computeStats(stores[j], level);
    return [d.key, { ...st, piles: d.kind === "variance" && core.pilesAtZero(stores[j], st.median) }];
  }));
}
