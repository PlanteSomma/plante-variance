// Checks the shipped maths against Plante & Plante (2026) and SciPy 1.18.
import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { loadCore, simulate } from "./load-core.mjs";

const c = loadCore();
// Relative closeness. Simulated limits use a wider tolerance than exact values.
const near = (got, want, rel, what = "") =>
  assert.ok(Math.abs(got - want) <= rel * Math.abs(want), `${what}: got ${got}, expected ${want} within ${rel * 100}%`);
const row = (s, [median, lo, hi], rel, what) => {
  if (median !== null) near(s.median, median, rel, what + " median");
  near(s.meLo, lo, rel, what + " lower");
  near(s.meHi, hi, rel, what + " upper");
};

const DYE = c.oneFromSummary(6, 5, 11271.5, 2451.25, 1527.5);
const GEN = c.oneFromSummary(6, 5, 8.3363, 14.9459, 5.6656);
const MUZZLE = c.twoFromSummary({ A: 4, B: 4, W: 2, MSA: 223, MSB: 30.71, MSAB: 28.63, MSW: 32.25, mean: 0 });
const MOTOR = c.twoFromSummary({ A: 10, B: 3, W: 3, MSA: 437.328, MSB: 19.633, MSAB: 2.695, MSW: 0.51111, mean: 35.8 });
const UNEVEN = "BatchA 12.1 11.8 12.4 11.9 12.2\nBatchB 15.2 14.8 15.5\nBatchC 13.0 12.7 13.3 12.9\nBatchD 12.0 12.3 11.7 12.1 11.9";

test("F distribution: paper section 3.3 and SciPy", () => {
  assert.equal(c.fCDF(1.055, 5, 18).toFixed(4), "0.5831");
  near(c.fCDF(3, 4, 10), 0.9276767777118597, 1e-10);
  near(c.fQuantile(0.95, 5, 24), 2.620654147862887, 1e-9);
});

test("chi-square quantiles, including the far lower tail", () => {
  for (const [p, k, want] of [[1e-6, 1, 1.5707963267957187e-12], [1e-3, 1, 1.5707971492624921e-6], [1e-8, 9, 0.08098713805727863], [0.5, 5, 4.351460191095527]])
    near(c.chi2QuantileFast(p, k), want, 1e-6, `chi2(${p}, ${k})`);
});

// The same file tests the Python package, so the two cannot drift apart.
for (const k of JSON.parse(readFileSync(new URL("./paper.json", import.meta.url), "utf8")).cases) {
  test(k.name, () => {
    const i = k.input, p = k.design === "oneway" ? c.oneFromSummary(i.B, i.W, i.MB, i.MW, i.mean) : c.twoFromSummary(i);
    if (k.ratio) {
      const r = c.ratioInfo(p, 0.05);
      near(r.meLo, k.ratio[0], k.ratio[2], "direct lower"); near(r.meHi, k.ratio[1], k.ratio[2], "direct upper");
      near(r.classicalLo, k.classical[0], k.classical[2], "classical lower"); near(r.classicalHi, k.classical[1], k.classical[2], "classical upper");
      assert.equal(r.truncated, k.classical[0] === 0);
    }
    const s = simulate(c, p);
    for (const [key, [median, lo, hi, rel]] of Object.entries(k.expect)) row(s[key], [median, lo, hi], rel, key);
  });
}

test("unequal groups: Propositions 4 and 5 against SciPy", () => {
  const p = c.computeOneRaw(c.parseOneRaw(UNEVEN));
  const ri = c.ratioInfo(p, 0.05);
  near(ri.meLo, 7.257923995819181, 1e-6); near(ri.meHi, 469.129302769364, 1e-6);
  const s = simulate(c, p);
  row(s.lambda, [39.1712, 7.25792, 469.129], 0.04, "ratio");
  row(s.sigmaB, [2.8405, 0.43545, 38.007], 0.05, "between");
});

test("unequal-group method agrees with Proposition 1 when sizes are equal", () => {
  const p = c.computeOneRaw(c.parseOneRaw("A 1 2 4\nB 6 9 7\nC 3 3 5"));
  const even = c.ratioInfo(p, 0.05), general = c.ratioInfo({ ...p, balanced: false }, 0.05);
  near(general.meLo, even.meLo, 1e-6); near(general.meHi, even.meHi, 1e-6);
});

test("at least two groups must have repeats, as the paper requires", () => {
  assert.throws(() => c.computeOneRaw(c.parseOneRaw("A 1 2\nB 3\nC 4")), /At least 2 groups need/);
  assert.doesNotThrow(() => c.computeOneRaw(c.parseOneRaw("A 1 2\nB 3 5\nC 4")));
});

test("a typo on the first line is an error, never a dropped group", () => {
  assert.throws(() => c.parseOneRaw("BatchA 12.1 11.8x 12.4\nBatchB 15.2 14.8\nBatchC 13 12.7"), /Line 1/);
  assert.throws(() => c.parseTwoRaw("P1 Al 10.2x\nP1 Al 10.6\nP1 Bo 12.1\nP2 Al 13.2\nP2 Bo 15"), /Line 1/);
});

test("a heading without numbers is skipped, and the page says so", () => {
  const g = c.parseOneRaw("group value\nA 1\nA 2\nB 3\nB 5");
  assert.equal(g.length, 2);
  assert.match(g.note, /skipped the first line/);
});

test("decimal commas are refused rather than split", () => {
  assert.throws(() => c.parseOneRaw("Lot1 10,5 11,2\nLot2 12,1 12,4"), /10\.5 for one number/);
  assert.throws(() => c.parseOneRaw("Lot1;10,5;11,2\nLot2;12,1;12,4"), /one number or two/);
  assert.throws(() => c.parseTwoRaw("P1 Al 10,2\nP1 Bo 12,1"), /one number or two/);
  assert.equal(c.parseOneRaw("A,10,11,9\nB,12,13,14")[0].values.length, 3);
  assert.equal(c.parseOneRaw("A, 10, 11, 9\nB, 12, 13, 14")[0].values.length, 3);
});

test("numeric columns: the page says how it read them", () => {
  assert.match(c.parseOneRaw("10.1 12.0\n10.1 12.4\n10.3 12.2\n9.9 12.1").note, /first column as group names/);
  assert.match(c.parseOneRaw("10.1 12.0\n10.2 12.4\n10.3 12.2").note, /each column as one group/);
});

test("raw dyestuff yields reproduce the paper's mean squares", () => {
  const p = c.computeOneRaw(c.parseOneRaw("A 1545 1440 1440 1520 1580\nB 1540 1555 1490 1560 1495\nC 1595 1550 1605 1510 1560\nD 1445 1440 1595 1465 1545\nE 1595 1630 1515 1635 1625\nF 1520 1455 1450 1480 1445"));
  near(p.MB, 11271.5, 1e-9); near(p.MW, 2451.25, 1e-9); near(p.grandMean, 1527.5, 1e-9);
});

test("pile-up at zero follows the paper's account of each example", () => {
  const N = 60000, piles = (p, k) => simulate(c, p, { N })[k].piles;
  assert.equal(piles(DYE, "sigmaB"), false);
  assert.equal(piles(GEN, "sigmaB"), true);
  assert.equal(piles(MUZZLE, "sigmaA"), false);
  assert.equal(piles(MUZZLE, "sigmaB"), true);
  assert.equal(piles(MUZZLE, "sigmaAB"), true);
  for (const k of ["sigmaA", "sigmaB", "sigmaAB", "sigmaW"]) assert.equal(piles(MOTOR, k), false, k);
});

test("a main source is named only when its whole range is above half", () => {
  const says = (p) => {
    const icc = simulate(c, p, { N: 60000 }).icc;
    const m = c.mainSource([{ key: "groups", st: icc }, { key: "repeats", st: c.restOf(icc) }]);
    return m.sure ? m.lead.key : "too early";
  };
  assert.equal(says(c.computeOneRaw(c.parseOneRaw(UNEVEN))), "groups");
  assert.equal(says(c.oneFromSummary(30, 10, 1, 1, 0)), "repeats");
  assert.equal(says(DYE), "too early");
});

test("names with spaces work when pasted from a spreadsheet", () => {
  const g = c.parseOneRaw("Batch 1\t10.1\t9.8\nBatch 2\t12.2\t11.9");
  assert.deepEqual(g.map((x) => [x.label, x.values]), [["Batch 1", [10.1, 9.8]], ["Batch 2", [12.2, 11.9]]]);
  assert.throws(() => c.parseOneRaw("Batch 1 10.1 9.8\nBatch 2 12.2 11.9"), /Batch1 and Batch2/);
  const p = c.parseTwoRaw("Cookie 1\tAna\t10\nCookie 1\tAna\t11\nCookie 1\tBen\t13\nCookie 1\tBen\t12\nCookie 2\tAna\t15\nCookie 2\tAna\t17\nCookie 2\tBen\t16\nCookie 2\tBen\t19");
  assert.deepEqual([p.Alevels, p.Blevels], [["Cookie 1", "Cookie 2"], ["Ana", "Ben"]]);
});

test("each simple example gives the kind of answer it is there to show", () => {
  const { EXAMPLES } = loadCore(["EXAMPLES"]);
  const got = Object.fromEntries(EXAMPLES.filter((x) => x.simple).map((x) => {
    const one = x.mode === "oneway";
    const p = one ? c.computeOneRaw(c.parseOneRaw(x.set.oneRaw)) : c.parseTwoRaw(x.set.twoRaw);
    const s = simulate(c, p, { N: 30000 });
    const m = c.mainSource(one
      ? [{ key: "groups", st: s.icc }, { key: "repeats", st: c.restOf(s.icc) }]
      : [{ key: "real", st: s.rhoP }, { key: "measuring", st: s.rhoM }]);
    return [x.name, m.sure ? m.lead.key : "too early"];
  }));
  assert.deepEqual(got, {
    "Cookies from four ovens": "groups",
    "Cookies from one careless baker": "repeats",
    "Dye batches from a real factory": "too early",
    "Cookies weighed with care": "real",
    "Cookies weighed in a hurry": "measuring",
    "Cookies weighed by only two people": "too early",
  });
});
