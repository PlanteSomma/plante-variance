// The page carries its own copy of the theme, so that it works as one offline file.
import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";

const read = (path) => readFileSync(new URL("../" + path, import.meta.url), "utf8");

test("index.html carries the current theme (run make theme)", () => {
  const css = ["startr-style-1.5.0.min.css", "plante.css"].map((f) => read("design/" + f).trimEnd() + "\n").join("");
  const inlined = read("index.html").split("/* theme:start */\n")[1].split("/* theme:end */")[0];
  assert.ok(inlined === css, "design/*.css changed without make theme");
});
