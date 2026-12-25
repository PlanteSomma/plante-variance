---
name: plante-design
description: Apply the André Plante house style, which draws on Swiss typography and is built on startr.style. Use when designing, restyling or reviewing any page, chart, report, slide or graphic for the Plante variance app, or when someone mentions the graphics standards manual, the mark, or DESIGN.md.
---

# The André Plante theme

Read `DESIGN.md` at the repo root first. Its tokens are the exact values. `design/standards-manual.html` shows every rule in use.

## The rule that matters most

Red is earned. In a result, use `--red` only for the source the page names as the main one. If the answer is "Too early to tell", the result has no red. The mark always keeps its red. Buttons, links, errors and headings are ink.

## Files

- `design/startr-style-1.5.0.min.css`: a pinned copy of the framework. Never edit it.
- `design/plante.css`: the three base colours, type classes and controls. Load it second.
- `design/mark.svg`: the mark.

## Restyle index.html

It is one file that works offline. Never add a link to another site.

1. Remove the old rules from its `<style>` block. Then add the framework and `plante.css`, in that order. Mixing the old rules with the new ones breaks both.
2. Keep these app rules: `body.technical .simple-only, body:not(.technical) .tech-only { display: none !important; }`, the table rules that stack rows on a phone, and the popover size.
3. Map the classes:

| Old | New |
|---|---|
| `.primary` | `.btn` |
| `.plain`, `.term` | `.btn-plain` |
| `.input` | `.field` |
| `.chip` | `.choice` |
| `.panel` | a section with `--bt:var(--heavy)` |
| `.soft` | `--c:var(--text-bright)` |
| `.small` | `.t-note` |
| `.headline` | `.t-title` |
| `.seg`, `.s0` to `.s3` | parts of `.bar`, coloured inline |
| `.dots circle` | `.dot` |
| `.note` | `.note` (a ruled notice, not `.t-note`, which is small text) |

4. In `dotSVG` and `histSVG`, replace the old class colours with the rules in DESIGN.md, under "Components".

## Build with startr.style

Put layout in inline props. Write the phone values first and add `-md` and `-lg` only where the layout changes.

```html
<section style="--d:grid; --gtc:minmax(0,1fr); --g:16px;
                --gtc-lg:repeat(12,minmax(0,1fr)); --g-lg:24px;
                --bt:var(--heavy); --pt:12px; --pb:64px">
  <h2 class="t-head" style="--gc-lg:1 / 5">Your answer</h2>
  <div style="--gc-lg:5 / 13">...</div>
</section>
```

Use a type class, not `--size` alone, because size and line height travel together: `t-note`, `t-lead`, `t-head`, `t-title`, `t-poster`. A plain `h3` is 20px bold.

## Colour, light and dark

Use startr.style's own names. They flip with `data-theme="light"` or `data-theme="dark"`, on `<html>` or on any part of a page. Never write a hex value or a separate dark rule.

- `--text-main` on `--background`: ink on paper. `--text-bright`: notes.
- `--red`: the named main source.
- Greys: put `--tone:45`, `--tone:16` or `--tone:30` on the element and read `var(--toned, #8a8a8a)` on that same element. It is not inherited.
- Text on ink or red is `var(--background)`. Text on a grey is `var(--text-main)`.

To follow the reader's system, put this in the `<head>`:

```html
<script>
  const dark = matchMedia("(prefers-color-scheme: dark)");
  const setTheme = () => document.documentElement.dataset.theme = dark.matches ? "dark" : "light";
  setTheme(); dark.addEventListener("change", setTheme);
</script>
```

## The bar and its range

Colour parts by position: tone 45, tone 16, paper, tone 30. Then, only if the page names a main source, make that part red. The others keep their greys.

```html
<!-- The page names a main source: groups -->
<div class="bar" role="img" aria-label="Groups 98%, repeats 2%">
  <div style="--fx:98 1 0; --bgc:var(--red); --c:var(--background)">Groups</div>
  <div style="--fx:2 1 0; --tone:16; --bgc:var(--toned, #d4d4d4); --c:var(--text-main)"></div>
</div>

<!-- Too early to tell -->
<div class="bar" role="img" aria-label="Groups 45%, repeats 55%">
  <div style="--fx:45 1 0; --tone:45; --bgc:var(--toned, #898989); --c:var(--text-main)">Groups</div>
  <div style="--fx:55 1 0; --tone:16; --bgc:var(--toned, #d4d4d4); --c:var(--text-main)">Repeats</div>
</div>

<!-- Under every bar: left is the low end, width is high minus low -->
<div class="scale" aria-hidden="true">
  <span class="half"></span>
  <span class="range" style="--left:9%; --w:76%"></span>
  <span class="best" style="--left:45%"></span>
</div>
<div class="ends" aria-hidden="true"><span>0%</span><span>50%</span><span>100%</span></div>
<p class="t-note">95% range for groups: 9% to 85%.</p>
```

Leave the label out of a part that is too narrow for it. Print each name and percentage in text below the bar.

## startr.style traps

- Inline props compile to `!important`, so a class cannot override one.
- `--br` sets both border radius and right border. Use `--bl`, `--bt` or `--bb` for rules.
- Breakpoint props apply on screen only. For print, add the `-pt` form, such as `--gtc-pt`.
- A misspelled prop fails without a message.

## Before you finish

1. One element dominates the screen.
2. Text is flush left, with square corners and no shadows or tints.
3. In charts, every circle is a measurement and every share is drawn exactly to size.
4. Every estimate has its range, and every answer ends with its limit.
5. It works at 320px and 375px with no sideways scroll, in dark mode, in high-contrast mode, in greyscale and in print.
6. No request goes to another site. `make test` passes if `index.html` changed.
