# TODO

> **Convention**: sections map to kanban columns. `# TODO:`, `# FIXME:` and
> `# BUG:` inline tags map to TODO, In Progress and Bugs. Checked items are Done.

## In Progress

- [ ] **Clearer for everyone**: people try the new page
  - [x] One continuous page, with a dot picture of the data
  - [x] One sentence, one bar, one next step
  - [x] Say "too early to tell" when the range allows either answer
  - [x] End each answer with its limit: where, not why (from Izzy's story review)
  - [ ] Izzy reviews the wording
  - [ ] Two people without statistics training try it unaided

## TODO

- [ ] **Publish**: the page first, then the package
  - [x] Review copy live at sage.education/variance, hidden from search engines
  - [x] Python package builds and passes the paper's tables
  - [x] Choose the repository, the licence and the package name
  - [x] Create `PlanteSomma/plante-variance` and push
  - [ ] Announce the page: remove its `noindex` line in `Startr/WEB-Sage.Education`
  - [x] Register trusted publishing on PyPI
  - [x] Publish the trial version 0.1.0rc1, which claims the name
  - [ ] Publish 0.1.0 after the outside review
- [ ] **Outside review**: Dr. Yogendra Chaubey
  - [x] Send the questions and a link to the review copy
  - [ ] Act on the reply

- [ ] **House style**: the André Plante theme, on startr.style
  - [x] `DESIGN.md`, the `plante-design` skill, the theme and the mark
  - [x] Three adversarial reviews, and the fixes they asked for
  - [x] Mark: one total over its two parts, on Fibonacci numbers
  - [x] Name: the theme is called André Plante
  - [x] Graphics standards manual: `design/standards-manual.html`
  - [x] Izzy approves the style, the mark and the name
  - [x] Restyle `index.html`, with both stylesheets inside the file

## Backlog

- [ ] **Supplementary Material**: check against the authors' programs
  - [ ] Obtain it from the Wiley article page or the journal
  - [ ] Test unequal groups against the wheat example (paper: [0.00776, 1.169])
  - [ ] Check the licence before copying any code
- [ ] **Open questions about the paper**: record, do not change the app
  - [ ] Table 3 prints 6.65 for factor B's median; we get 5.65
  - [ ] Table 4's capability ratio uses measurement variance, not process variance

## Bugs

_None known._

## Done

- [x] **Match the paper**: correct results first
  - [x] Tests from the paper's Tables 2, 3 and 5
  - [x] Fix `fCDF`, the chi-square fallback and the replication rule
  - [x] Stop silent wrong answers in parsing and rendering
  - [x] Correct labels and warnings
  - [x] Remove the unused toolkit, duplicate maths and layered CSS
