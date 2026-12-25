---
version: alpha
name: André Plante
description: A house style that draws on Swiss typography, for an app that shows where differences come from.
colors:
  primary: "#111111"
  secondary: "#676767"
  tertiary: "#D52B1E"
  neutral: "#FFFFFF"
  on-primary: "#FFFFFF"
  on-tertiary: "#FFFFFF"
  tone-45: "#898989"
  tone-30: "#AEAEAE"
  tone-16: "#D4D4D4"
  dark:
    primary: "#FFFFFF"
    secondary: "#DBDBDB"
    tertiary: "#FF5A47"
    neutral: "#111111"
    on-primary: "#111111"
    on-tertiary: "#111111"
    tone-45: "#717171"
    tone-30: "#4E4E4E"
    tone-16: "#303030"
typography:
  poster: { fontFamily: Helvetica, fontSize: 104px, fontWeight: 700, lineHeight: 96px, letterSpacing: -0.03em }
  title: { fontFamily: Helvetica, fontSize: 40px, fontWeight: 700, lineHeight: 40px, letterSpacing: -0.02em }
  head: { fontFamily: Helvetica, fontSize: 28px, fontWeight: 700, lineHeight: 32px, letterSpacing: -0.01em }
  subhead: { fontFamily: Helvetica, fontSize: 20px, fontWeight: 700, lineHeight: 28px }
  lead: { fontFamily: Helvetica, fontSize: 20px, fontWeight: 400, lineHeight: 28px }
  body: { fontFamily: Helvetica, fontSize: 16px, fontWeight: 400, lineHeight: 24px }
  body-bold: { fontFamily: Helvetica, fontSize: 16px, fontWeight: 700, lineHeight: 24px }
  note: { fontFamily: Helvetica, fontSize: 13px, fontWeight: 400, lineHeight: 20px }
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
  error: { backgroundColor: "{colors.neutral}", textColor: "{colors.primary}", typography: "{typography.body-bold}", padding: 12px }
  bar-main: { backgroundColor: "{colors.tertiary}", textColor: "{colors.on-tertiary}" }
  bar-first: { backgroundColor: "{colors.tone-45}", textColor: "{colors.primary}" }
  bar-second: { backgroundColor: "{colors.tone-16}", textColor: "{colors.primary}" }
  bar-fourth: { backgroundColor: "{colors.tone-30}", textColor: "{colors.primary}" }
omitted:
  - section: motion
    reason: "Nothing moves except the progress bar. State changes are instant."
---

# André Plante

The tokens above are the exact values. `design/plante.css` puts them on startr.style. `design/standards-manual.html` shows them in use.

## Overview

The app takes measurements and says where their differences come from. It serves people with no statistics training and people who read the paper.

The style is named for Dr. André Plante, whose method the app shares. It draws on the Swiss typography of the 1950s and 60s, as public agencies adapted it for their standards manuals in the 1970s: clear sans-serif type, an underlying grid, and diagrams that carry facts. It is a present-day system for a small web app, not a reproduction. Dark mode, large buttons and the 8px unit are ours.

**The central rule: red is earned.** In a result, red marks only the source the page names as the main one, and that source is always more than half. When the answer is "Too early to tell", the result has no red. The mark always has red.

**One red word in a heading.** Each heading on the page may have one word or short phrase in red, for rhythm and emphasis. In the headline of an answer, that word must be the named source. "Too early to tell" stays ink.

Red was André's favourite colour. He always wore it when he taught at UQAM.

## Colors

Two inks on paper. Use the startr.style names in code, never the hex values.

| Name | Light | Dark | Use |
|---|---|---|---|
| `--text-main` (ink) | #111111 | #FFFFFF | Text, rules, buttons, dots, axes |
| `--background` (paper) | #FFFFFF | #111111 | Ground, and text on any solid fill |
| `--red` (signal red) | #D52B1E | #FF5A47 | The named main source, and the mark |
| `--text-bright` (soft ink) | #676767 | #DBDBDB | Notes and units, never body text |
| `--tone:45` | #898989 | #717171 | First source in a bar |
| `--tone:16` | #D4D4D4 | #303030 | Second source in a bar |
| `--tone:30` | #AEAEAE | #4E4E4E | Fourth source in a bar |

Only `--black`, `--white` and `--red` are set by hand, once per theme, in `design/plante.css`. startr.style derives the rest. The page follows the reader's device until they use the "Dark mode" or "Light mode" button, which names what it will do. To switch, set `data-theme` to `light` or `dark` on `<html>`, or on any one part of a page. Components need no dark rules of their own.

**Bar colours go by position,** in the order the app lists its sources: tone 45, tone 16, paper, tone 30. If the page names a main source, that part turns red and the others keep their greys. No part is ever solid ink. Every part has a 1px ink outline, a written name and a percentage, so colour is never the only clue.

**Red also has limits:**

- It is never a button, link, error, background or whole heading, and never more than one phrase in a heading. Body text has none.
- Beside a red result, print "In the bar, red marks the main source, not a problem."
- The picture of the data before a run has no red.
- If the reader changes the numbers after a run, the old result loses its red.

## Typography

Helvetica, then Helvetica Neue, then Arial. Android and Linux use their own close match. Nothing is downloaded. There are two weights, 400 and 700. Code samples are the one use of a monospaced face.

- Set text flush left and ragged right, in sentence case, about 62 characters wide at most (52ch).
- Make contrast with size. A heading is always bold and at least one step larger than its text.
- Tighten letter spacing only from 28px up. Never space letters out.
- Use tabular figures. Align number columns right.
- Use italics only for titles of works and mathematical variables.
- The title size is 32px on a phone and 40px from 768px.
- The headline of an answer uses the poster size, but stops at 72px.
- The poster size is 44px on a phone, 72px from 768px and 104px from 1280px.

## Layout

- The unit is 8px. Text sits on a 4px half-step.
- A phone has one column with 16px margins. From 1024px there are 12 columns with 24px gutters.
- On wide screens the section number and title take columns 1 to 4. Content takes columns 5 to 12.
- Leave columns empty when there is nothing to say. Do not centre a block to fill the space.
- Write the phone layout first, then add `-md` and `-lg` props where the layout changes.

## Elevation & Depth

There is none. No shadows, gradients, blur or tinted panels. A 4px rule opens a section and a 1px rule separates items inside it. A 1px frame is used only to show a screen or a palette in the manual.

## Shapes

Corners are square. In the dot chart and the share bar, shape carries meaning:

- **A circle is one measurement.**
- **A rectangle is a share of the total,** drawn exactly to size.
- **A narrow upright bar is a middle value:** a group's average, or the best single answer.

Histograms are the exception. Their bars are counts.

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
- **Bar:** 72px high, with 2px between parts. Size each part with `--fx`, such as `--fx:98 1 0`, and never give a part a minimum width.
- **Range:** goes under every bar, on a scale from 0 to 100% with a tick at half. It shows the source that the sentence names, with an upright bar at the best single answer. Name the source and print the level, such as "95% range for groups: 9% to 85%".
- **"May make no real difference":** print the note under the range. That source keeps its grey.
- **Dot chart:** one row per group and one circle per measurement. Stack equal measurements so none is hidden. Draw the average behind the circles. Averages turn red only in a one-way design where the groups are the named main source. In every other case they are ink.
- **Histogram:** bars in tone 45, an ink line at the middle, and the range labelled below.
- **Table:** a 4px rule on top, 1px rules between rows, no vertical lines, no stripes.
- **Error:** a 2px ink outline, bold text, starting with "Fix this:".
- **Focus:** a 3px ink outline, 3px away.

## Do's and Don'ts

- Do keep one dominant element on each screen.
- Do number figures and refer to them by number.
- Do test every page at 320px and 375px, in dark mode, in high-contrast mode, in greyscale and in print.
- Do allow for names of up to 40 characters.
- Don't write a hex value in a component. Use the colour names above.
- Don't add a third colour, a second typeface or a third weight.
- Don't add icons, textures, paper effects or fake ageing. The period shows in the structure.
- Don't load fonts, scripts or styles from another site. The app promises that numbers stay on the device.
