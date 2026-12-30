---
name: charts
description: Guides charts and graphs that the general public understands at first glance, covering which chart fits which question, titles that state the finding, labels, good and bad status colors, color blindness, missing data, phone layout, and a five-second check. Use when making, choosing, restyling, or reviewing any chart, graph, plot, or data display that people outside the team will read, even when the user only says "show this data" or "make this graph clearer". Not for the layout of the page around it, which is the web-design skill, or for images made to be shared, which is the share-cards skill.
---

# Charts for the public

A chart answers one question. If a stranger cannot say the answer after five seconds, the chart failed, however correct it is.

## Decide before drawing

Write these three lines first:

1. **Question:** the one thing a reader came to find out, in their words. "When should I call?" and not "answer rate by hour".
2. **Answer:** the finding as a sentence, taken from the data.
3. **Measure:** the one number that answers it, framed so that higher is better.

If the answer fits in a sentence, print the sentence large and let the chart support it. Some questions need no chart.

## Pick the plainest form that answers it

| Question | Use | Avoid |
|---|---|---|
| How is this one thing doing? | One bar split into two to four labeled parts | Donut, gauge, three equal stat boxes |
| When is best or worst? | Columns of the one measure from zero, best and worst labeled | A stacked column per hour, a radial clock |
| Which is best or worst? | Sorted horizontal bars, value at the end of each | A bar for every item with no names |
| Same thing across days or places | Horizontal bars in their natural order | A line joining unrelated items |
| How did it change? | One line, with the key point labeled | Many lines with a legend |
| These two, compared | Two bars from one edge, and the difference in words | Two pies, two stacked bars |
| Hours across a whole week | Best and worst in words, then named parts of the day | A heatmap as the first thing shown |

- **Never compare a middle segment.** In a row of stacked bars only the piece on the baseline can be compared. If the measure you care about floats in the middle, chart it alone.
- **Bars start at zero.** Charts that sit side by side share one scale.
- **A grid of numbers is a table.** Offer it behind "See every hour", below the answer.
- **Group before you plot.** Six named parts of the day beat 24 bars. Show the top five, the bottom five and the reader's own item, not all 118. Keep the full list one step away.

## Put the words on the chart

- **The title states the finding:** "Call after 11 am", not "Calls by hour". Readers remember the title even when it disagrees with the chart, so build both from the same data and check that they match. A title that names 6 am as best cannot sit above a taller 5 am bar.
- **One line under it** says what is measured, where and when.
- **Label the marks directly.** On a split bar, print the value and the word above or below the part they belong to. A list of colored squares next to the chart is a legend. Use one only when labels cannot fit, in the same order as the marks.
- **Whole numbers.** A decimal needs a reason. Parts of a whole still add up to 100 after rounding.
- **Say each number once.** Not on the bar, in a legend and in a sentence.
- **Do the comparison for the reader:** "12 points better than Tuesday". Many adults cannot read the difference between two bars.
- **Say what a share is a share of,** and keep that noun everywhere. Never name a cause the data does not hold.

## Color that explains itself

- **Use the meaning people already know:** green is good, orange is careful, red is bad. Use plain versions of them. Do not split one meaning into two shades, such as crimson and red. People stop to decode it.
- **Decide good and bad from the reader's side.** A bus that comes early is a missed bus.
- **Red goes to the state people already call bad.** Give a second kind of problem its own hue and its name. If you have to explain a color, change it.
- **No invented verdicts.** Do not turn a bar red below a cutoff you made up. If everything shown is the good measure, every bar is green, and a label marks the worst.
- **Gray means no data or background.** Never use it for a real result.
- **Color is never the only signal.** Add the word, and a fixed position or order. About 1 in 12 men cannot easily tell red from green.
- **Leave a gap** in the background color between touching segments.
- **Keep brand and category colors off the data.** Put them on a badge or a name, in a different shape from the marks.

Run `check_colors.py` in this folder on the final colors. It reports contrast and how well each pair survives color blindness and grayscale:

```sh
python3 check_colors.py '#ffffff' good=#2aa148 careful=#d67a00 bad=#cc1f1a
```

Contrast under 3 to 1 needs a darker color. A pair marked `close` may stay only if its words and order are always visible.

Before you apply a new set of status colors across a product, show me one picture of it on real numbers, with one or two alternatives.

## Honest gaps

- **Missing is not zero.** Keep the slot, mark it with a dash or an empty box, and say why once in words.
- **Set one minimum sample** and use it for drawing, for "best" and for "worst". The most extreme values usually come from the smallest samples.
- **Do not draw detail you lack:** no smooth line across a gap, no spread you did not measure.

## On a phone

- Design at 375 px first. Names stay horizontal, so long names mean horizontal bars.
- The point survives a screenshot. Nothing essential is behind a hover or a tap.
- Marks narrower than 24 px need a second control, such as previous and next buttons.
- Leave empty space around the chart. One chart per screen.
- Give the same facts as text or a real table for screen readers.

## Check it

1. Render it with the real data at 375 px and 1280 px and look at it. The browser-check skill says how.
2. Cover the title. Can you still tell which parts are good? Cover the chart. Does the title still give the answer?
3. Recompute three printed values, and the best and worst, from the source file.
4. Try the hardest data: the longest name, the most items, a missing value, a part under 5 percent.
5. If I can reach real readers, suggest showing it to five of them for five seconds and asking what it says.

## Report

Give me the question, the answer, the form you chose and why, what the color check said, and what you did not check.
