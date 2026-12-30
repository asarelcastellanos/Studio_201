---
name: web-design
description: Guides the visual design of web pages and components so they look chosen for the product instead of generic, covering direction, typography, color, layout, states, motion, and interface copy, plus a check of the rendered page. Use when designing, building, restyling, or reviewing a web page, landing page, dashboard, or UI component, even when the user only says "build me a site" or "make this look better". Not for accessibility testing or page speed, which are the web-accessibility and web-performance skills.
---

# Web design

A generic page comes from choices nobody made. Decide the design first, build it, then look at the result.

## Start from what exists

- If the project has a design system, tokens, a component library, or a brand, read it and follow it. It wins over this skill.
- My brief wins over this skill too, including when it asks for a look listed below as a default.
- Use the real content: the actual product name, real copy, real numbers. Never invent metrics, testimonials, or customer logos. Leave a gap and tell me instead.

## Decide the direction before writing code

Write this plan first, in five lines:

1. **Job:** who the page is for and the one thing it must get them to do.
2. **Kind:** a marketing page, a tool, or a public data page. A tool or dashboard is dense and quiet. It has no hero, and the user's data comes first. A public data page shows figures to people who came with one question. It is not a dashboard: see "Public data pages".
3. **Color:** four to six hex values with roles: background, surface, text, muted text, one accent.
4. **Type:** one or two typefaces and the role of each.
5. **Signature:** the one memorable thing, taken from the product's own world: its materials, its trade, its vocabulary. Everything else stays quiet.

Then test the plan against the defaults below. A reason has to come from this product, not from its category. "Coffee is warm, so cream and terracotta" and "habit apps are friendly, so purple" are the category talking. If a line matches a default, or would suit any other product in the category, replace it and say what changed.

## Defaults to catch

These appear when nothing was decided. None is banned, but each needs a reason that comes from the direction. Trading one default for the next most common one is not a fix: Inter for Space Grotesk, a purple gradient for cream and terracotta.

- **Type:** Inter, Roboto, Arial, or the system stack as the only face. Space Grotesk, Geist, Fraunces, or Playfair as the "distinctive" one. One headline word in italic or an accent color.
- **Color:** a purple or blue gradient on white. Neon green or cyan on near-black. A cream background with a serif headline and a terracotta accent. Gradient text, glow shadows, blurred color blobs, frosted glass.
- **Layout:** three identical cards of icon, heading, and text. Cards inside cards. Every section in its own floating card. A hero made of a big number, a small label, and a row of stats.
- **Parts:** an uppercase letter-spaced label above every heading. 01, 02, 03 markers on things that are not a sequence. Rows of pills. Pulsing dots. One corner radius and one soft gray shadow on everything.
- **Motion:** a fade and slide up on every section. A hover lift on every card.
- **Icons:** emoji or Unicode symbols as icons. Hand-drawn SVG illustrations. Use the project's icon set, one real icon library, or none.
- **Copy:** elevate, seamless, supercharge, unlock. "Not X. Y." An arrow after every link. "A · B · C" strings. John Doe and Acme.

## Public data pages

A report, a score, a set of results, or statistics about a place or a service. These pages feel crowded because of their numbers, not their words.

- **The first phone screen holds one answer:** what this is about, one sentence with at most one main number, and at most one drawing. No row of stats.
- **Budget what is visible.** At 390 px wide, aim for three or fewer separate figures and two or fewer controls per screen. On desktop, four and three. Dates count as figures. One small chart with its own labels counts as one. Calm reference pages show one or two.
- **One question per section,** with a heading that says the answer. Do not set two answers side by side on desktop to fill the width.
- **Space between sections is about four times the space inside them:** 96 px or more on a phone, about 144 to 176 px on desktop.
- **Three levels of detail.** First the sentence and the drawing. Then the same sentence for the reader's own place, time, or item. Then the full tables, closed in `<details>`. If level three is open at the start, the page is a dashboard again.
- **Turn a form into a sentence when it has two or three choices:** "I call on [Monday] in the [morning]", with real `<select>` elements inside it. The answer changes in place, and the choice goes in the address so a link brings it back.
- **Advice before evidence:** "Call after 11 am", then the figure behind it.
- **Method in three short lines** where the reader needs it: what was counted, when, how many. The rest sits one step away.

To cut a crowded page, count figures and controls on each screen first. Remove, merge, or fold numbers until it meets the budget. Only then adjust the spacing. Extra space around too many numbers makes a longer crowded page.

For the charts themselves, use the charts skill.

## The floor every page meets

- **Text:** body at 16 px or larger, line height about 1.5, lines of 45 to 75 characters. Heading sizes step by at least 1.25 times. `text-wrap: balance` on headings, `tabular-nums` on numbers in columns.
- **Space:** every gap comes from one scale, such as multiples of 4 px. Less space inside a group than between groups. More space above a heading than below it.
- **Color:** the accent marks the main action and little else. Text contrast is at least 4.5 to 1.
- **Shape:** an inner corner radius is never larger than the outer one. Cards are for repeated items, not for wrapping sections.
- **States:** every control has hover, focus, pressed, and disabled states. Every view of data has loading, empty, and error states.
- **Motion:** 100 to 300 ms with ease-out. Animate only `transform` and `opacity`, never `transition: all`. Use motion to show what changed after an action. Respect `prefers-reduced-motion`.
- **Copy:** a button says what it does, "Save changes" and not "Submit". An error says what went wrong and how to fix it. Sentence case.
- **Sizes:** the layout works from 320 px wide to a wide desktop, with no horizontal scroll.

## Look at the result

The code is not the design. The rendered page is.

1. Open the page in a browser and take screenshots at 375 px and 1280 px wide. The browser-check skill says how.
2. Compare them with the plan, the defaults list, and the floor. Look for what the code hides: text that overflows, uneven gaps, weak contrast, a crowded mobile layout. On a public data page, count the figures and controls on each phone screen.
3. Fix what you find and look again. Stop after three rounds.

If the session has no way to render the page, say the design was not checked by eye.

## Finish the page

A page you built, or whose markup you changed, also has to meet the web-accessibility and web-performance skills. Read both and run their checks before you report. A public page also needs the web-seo skill.

## Report

Give me the five-line plan as built, what you checked in the render, and anything left unchecked.
