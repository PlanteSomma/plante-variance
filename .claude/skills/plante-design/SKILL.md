---
name: plante-design
description: Apply the Plante Variance house style, a 1970s International Typographic Style system built on startr.style. Use when designing, restyling or reviewing any page, chart, report, slide or graphic for the Plante variance app, or when someone mentions the graphics standards manual, the mark, or DESIGN.md.
---

# Plante Variance design

Read `DESIGN.md` at the repo root first. Its tokens are the exact values. `design/standards-manual.html` shows every rule in use.

## The rule that matters most

Red is earned. Use `--red` only for the source the page names as the main one, and for the mark. If the answer is "Too early to tell", the result has no red. Buttons, links, errors and headings are ink.

## Files

- `design/startr-style-1.5.0.min.css`: a pinned copy of the framework. Never edit it.
- `design/plante.css`: the three base colours, type classes and controls. Load it second.
- `design/mark.svg`: the mark.

`index.html` is one file that works offline. Never add a link to another site. To restyle it, put both stylesheets inside its `<style>` block.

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

Use a type class, not `--size` alone, because size and line height travel together: `t-note`, `t-lead`, `t-head`, `t-title`, `t-poster`.

## Colour, light and dark

Use startr.style's own names. They flip with `data-theme="light"` or `data-theme="dark"`, on `<html>` or on any part of a page. Never write a hex value or a separate dark rule.

- `--text-main` on `--background`: ink on paper. `--text-bright`: notes.
- `--red`: the named main source.
- Greys: put `--tone:45` or `--tone:16` on the element and read `var(--toned, #8a8a8a)` on that same element. It is not inherited.
- Text on ink or red is `var(--background)`. Text on a grey is `var(--text-main)`.

To follow the reader's system, put this in the `<head>`:

```html
<script>
  const dark = matchMedia("(prefers-color-scheme: dark)");
  const setTheme = () => document.documentElement.dataset.theme = dark.matches ? "dark" : "light";
  setTheme(); dark.addEventListener("change", setTheme);
</script>
```

## The bar

```html
<!-- The page names a main source -->
<div class="bar" role="img" aria-label="Groups 98%, repeats 2%">
  <div style="--bgc:var(--red); --c:var(--background); --w:98%">Groups</div>
  <div style="--tone:45; --bgc:var(--toned, #8a8a8a); --c:var(--text-main); --w:2%"></div>
</div>
```

When it is too early to tell, the first part is `--bgc:var(--text-main)` instead. Nothing else changes.

Print each name and percentage in text below the bar.

## startr.style traps

- Inline props compile to `!important`, so a class cannot override one.
- `--br` sets both border radius and right border. Use `--bl`, `--bt` or `--bb` for rules.
- Breakpoint props apply on screen only. For print, add the `-pt` form, such as `--gtc-pt`.
- A misspelled prop fails without a message.

## Before you finish

1. One element dominates the screen.
2. Text is flush left, with square corners and no shadows or tints.
3. Every circle is a measurement and every rectangle is a share.
4. Every estimate has its range, and every answer ends with its limit.
5. It works at 375px with no sideways scroll, in dark mode, in greyscale and in print.
6. No request goes to another site. `make test` passes if `index.html` changed.
