---
version: alpha
name: Plante Variance
description: A 1970s International Typographic Style system for an app that shows where differences come from.
colors:
  primary: "#111111"
  secondary: "#676767"
  tertiary: "#D52B1E"
  neutral: "#FFFFFF"
  on-primary: "#FFFFFF"
  on-tertiary: "#FFFFFF"
  tone-45: "#898989"
  tone-16: "#D4D4D4"
  dark:
    primary: "#FFFFFF"
    secondary: "#DBDBDB"
    tertiary: "#FF5A47"
    neutral: "#111111"
    on-primary: "#111111"
    on-tertiary: "#111111"
    tone-45: "#717171"
    tone-16: "#303030"
typography:
  poster: { fontFamily: Helvetica Neue, fontSize: 104px, fontWeight: 700, lineHeight: 96px, letterSpacing: -0.03em }
  title: { fontFamily: Helvetica Neue, fontSize: 40px, fontWeight: 700, lineHeight: 40px, letterSpacing: -0.02em }
  head: { fontFamily: Helvetica Neue, fontSize: 28px, fontWeight: 700, lineHeight: 32px, letterSpacing: -0.01em }
  lead: { fontFamily: Helvetica Neue, fontSize: 20px, fontWeight: 400, lineHeight: 28px }
  body: { fontFamily: Helvetica Neue, fontSize: 16px, fontWeight: 400, lineHeight: 24px }
  body-bold: { fontFamily: Helvetica Neue, fontSize: 16px, fontWeight: 700, lineHeight: 24px }
  note: { fontFamily: Helvetica Neue, fontSize: 13px, fontWeight: 400, lineHeight: 20px }
rounded:
  none: 0px
spacing:
  half: 4px
  unit: 8px
  gutter: 16px
  gutter-wide: 24px
  block: 32px
  section: 96px
components:
  button: { backgroundColor: "{colors.primary}", textColor: "{colors.on-primary}", typography: "{typography.body-bold}", rounded: "{rounded.none}", padding: 12px, height: 48px }
  button-hover: { backgroundColor: "{colors.secondary}", textColor: "{colors.on-primary}" }
  field: { backgroundColor: "{colors.neutral}", textColor: "{colors.primary}", typography: "{typography.body}", rounded: "{rounded.none}", padding: 12px, height: 48px }
  error: { backgroundColor: "{colors.primary}", textColor: "{colors.on-primary}", typography: "{typography.body-bold}", padding: 12px }
  bar-lead: { backgroundColor: "{colors.tertiary}", textColor: "{colors.on-tertiary}" }
  bar-second: { backgroundColor: "{colors.tone-45}", textColor: "{colors.primary}" }
  bar-third: { backgroundColor: "{colors.tone-16}", textColor: "{colors.primary}" }
omitted:
  - section: motion
    reason: "Nothing moves except the progress bar. State changes are instant."
---

# Plante Variance

The tokens above are the exact values. `design/plante.css` puts them on startr.style. `design/standards-manual.html` shows them in use.

## Overview

The app takes measurements and says where their differences come from. It serves people with no statistics training and people who read the paper.

The style is the International Typographic Style as science and public agencies used it in the 1970s: one typeface, a visible grid, two inks, and real diagrams in place of decoration. It suits this subject because it presents facts plainly and lets the reader judge.

**The central rule: red is earned.** Red means the page can name a main source. When the answer is "Too early to tell", the result has no red in it.

## Colors

Two inks on paper. Use the startr.style names in code, never the hex values.

| Name | Light | Dark | Use |
|---|---|---|---|
| `--text-main` (ink) | #111111 | #FFFFFF | Text, rules, buttons, dots, axes |
| `--background` (paper) | #FFFFFF | #111111 | Ground, and text on any solid fill |
| `--red` (signal red) | #D52B1E | #FF5A47 | The named main source, and the mark |
| `--text-bright` (soft ink) | #676767 | #DBDBDB | Notes and units, never body text |
| `--tone:45` | #898989 | #717171 | Second source in a bar |
| `--tone:16` | #D4D4D4 | #303030 | Third source in a bar |

Only `--black`, `--white` and `--red` are set by hand, once per theme, in `design/plante.css`. startr.style derives the rest. To switch, set `data-theme` to `light` or `dark` on `<html>`, or on any one part of a page. Components need no dark rules of their own.

Red is never a button, link, heading, error or background. A fourth source is paper with an ink outline. Every part of a bar also has a written name and percentage, so colour is never the only clue.

## Typography

Helvetica Neue, then Helvetica, then Arial. Nothing is downloaded. There are two weights, 400 and 700.

- Set text flush left and ragged right, in sentence case, at most 62 characters wide.
- Make contrast with size. Jump at least two steps between a heading and its text.
- Tighten letter spacing only from 28px up. Never space letters out.
- Use tabular figures. Align number columns right.
- Use italics only for titles of works and mathematical variables.
- The poster size is 44px on a phone, 72px from 768px and 104px from 1280px.

## Layout

- The unit is 8px. Text sits on a 4px half-step.
- A phone has 4 columns with 16px margins and gutters. From 1024px there are 12 columns with 24px gutters.
- On wide screens the section number and title take columns 1 to 4. Content takes columns 5 to 12.
- Leave columns empty when there is nothing to say. Do not centre a block to fill the space.
- Write the phone layout first, then add `-md` and `-lg` props where the layout changes.

## Elevation & Depth

There is none. No shadows, gradients, blur or tinted panels. A 4px rule opens a section and a 1px rule separates items inside it.

## Shapes

Corners are square. Shape carries meaning:

- **A circle is one measurement.**
- **A rectangle is a share of the total.**
- **A narrow upright bar is an average.**

Do not use these shapes as decoration.

## Voice & Content Strategy

- Give the answer first, then the range, then the next step.
- Prefer everyday words: "groups", "repeats", "too early to tell".
- Always print a range beside an estimate. Never call it a confidence interval.
- End each answer with its limit: where, not why.
- Label a button with what it does: "Show me the answer".

## Components

- **Mark:** one total over its two parts, built from Fibonacci numbers. On a 16 by 16 grid with a margin of 1: the total is ink, 14 by 5. Below a gap of 1, the main source is red, 8 by 8. After another gap of 1, the rest is ink, 5 by 8. Red takes 8 of the 13 units, close to the golden split, so it is always the larger part. Keep 3 units clear around it. Use it at 16px, 32px or any other multiple of 16 where edges must be crisp. In one ink, print every part in that ink. The file follows light and dark: `@design/mark.svg`.
- **Button:** ink block, bold label set left, at least 48px high. One per step. Second actions are bold underlined text.
- **Field:** 1px ink outline, with its label above.
- **Choice:** a 1px top rule, which becomes 8px when chosen.
- **Bar:** 72px high, with 2px between parts. Fill the main source with `--red` only when the page names one. Otherwise fill it with `--text-main`.
- **Dot chart:** one row per group and one circle per measurement. Averages turn red under the same rule as the bar.
- **Table:** a 4px rule on top, 1px rules between rows, no vertical lines, no stripes.
- **Error:** white on ink, starting with what to fix.
- **Focus:** a 3px ink outline, 3px away.

## Do's and Don'ts

- Do keep one dominant element on each screen.
- Do number figures and refer to them by number.
- Do test every page at 375px, in dark mode, in greyscale and in print.
- Don't write a hex value in a component. Use the colour names above.
- Don't add a third colour, a second typeface or a third weight.
- Don't add icons, textures, paper effects or fake ageing. The period shows in the structure.
- Don't load fonts, scripts or styles from another site. The app promises that numbers stay on the device.
