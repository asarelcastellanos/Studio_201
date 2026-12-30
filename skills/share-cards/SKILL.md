---
name: share-cards
description: Guides images built to be shared from a site or app, such as social media cards, stat cards, and result cards, covering size, layout, wording, fonts, the facts a card needs once it leaves the page, and the share, copy, and save buttons. Use when building or reviewing a share button, a downloadable or generated image, a "wrapped" or results card, or anything people will post or send to friends, even when the user only says "make this shareable". Not for the og:image shown when a link is pasted, which is the web-seo skill, or for charts on a page, which is the charts skill.
---

# Share cards

A card is seen by someone who has never visited the site, about 360 px wide, for two seconds, between other posts. Design for that person.

## One card, one claim

Before drawing, write the claim as one sentence that is true word for word: what was measured, where, when. "54% of calls on Mondays from 9 to 10 am were answered within 5 minutes." No cause, no blame, and no stronger word than the data has. People repeat the claim, not the chart.

## Layout, top to bottom

1. **Whose result it is.** One small line: a name, a badge.
2. **The lead.** One number or a few words, the largest thing on the card, at least 10 percent of its height, in the top third.
3. **The claim,** finishing the number's sentence.
4. **One drawing** from the product's own world, or one plain chart with its parts labeled. Leave it out if the number is enough.
5. **One quiet block of facts,** then the short address and the site's name.

- **Say each number once,** not "54%" and then "54.3%".
- **Label the parts of a chart where they are.** Print the value and the word right above or below each part. A list of colored squares is one more thing to decode.
- **Color carries meaning:** green for good, orange for careful, red for bad, with the lead number in the color of its own part when the contrast allows. The charts skill has the full rules.
- **Four to eight elements.** If a logo or badge is louder than the claim, shrink it.
- **It should look like the product with the logo covered.** Reuse the product's drawings, type, and colors. If the product has none, use one color, one typeface, and a lot of empty space.
- **Leave out** gradients behind text, stock patterns, slogans, QR codes, hashtags, and any joke about the people in the data.

## What it needs once it is away from the page

- What the share is a share of, how many were counted, and the dates.
- What any judgment word means: "on time", "fast", "good".
- All parts of a split when the claim names only one, so nothing is hidden.
- **If it is a best or a worst, say so:** "Slowest of 78 hours". Give the average for scale. People mostly share extremes, and an unmarked one misleads.
- Who made it. If it is about an organization that did not make it, say it is independent, and do not use their logo or copy their signs.
- A short printed address. Many apps drop the link when an image is shared.

Whole percentages, unless a decimal changes the meaning.

## Size and type

| | |
|---|---|
| Default | 1200 by 1500 px (4:5). The tallest shape that most feeds show whole. |
| Stories, only if wanted | 1080 by 1920 px. Keep the top 14 percent and the bottom 20 percent free of text. |
| Margin | 72 px or more, because some profile grids crop the sides |
| Smallest text | 3.25 percent of the width, which is 39 px at 1200 |
| Format | PNG for flat color and text |

- **Put the font in the image.** Phones do not share fonts, and an SVG drawn to a canvas cannot use the page's fonts. Embed a free font as base64 in the SVG, or load it with `document.fonts.load()` before drawing to a canvas. Arimo matches Arial and Helvetica widths. Check the license.
- **Measure text, never count characters.** Test the longest name you have, then wrap or shrink it.

## The buttons

- **One main button and at most two quiet ones.** On a phone: Share, then Save image and Copy link. On desktop: Copy image, then Save image and Copy link. Hide what the browser cannot do, and move the rest up.
- **Draw the image before the tap.** Safari refuses `navigator.share()` and clipboard writes after a wait. Prepare the `File` when the panel opens and call `share()` as the first thing in the click handler.
- **Share the file alone:** `navigator.share({ files: [file] })`, after `navigator.canShare({ files: [file] })`. Adding `text`, `title`, or `url` makes some apps drop the picture.
- **Copy an image with a promise:** `navigator.clipboard.write([new ClipboardItem({ 'image/png': blobPromise })])`.
- **A closed share sheet is not an error.** Ignore `AbortError`. For any other failure, offer Save image.
- **Copy link points to that exact result,** not to the home page.
- **Say it worked:** "Copied", in place, and in a live region.
- Show the card before it is sent, with alt text that gives the claim. Other apps do not receive that alt text.
- One quiet share action beside each result worth sharing. A page of loud share buttons gets ignored.

## Check it

1. Export the real PNG through the button, not a screenshot of the preview. Open it and look at it at full size.
2. Shrink it to 360 px wide and look again. Is the claim the first thing you read? Can you read the smallest line?
3. Try the hardest cases: longest name, a number of 0, 9 and 100, a missing value, the most items.
4. Compare every number with the source, and read the claim to yourself with the page closed. Does it still make sense and stay fair?
5. Click each button in a desktop browser and paste the copied image somewhere.

A real phone is the only proof that sharing works. If you did not use one, list what I should try: Messages, WhatsApp, and Instagram, on an iPhone and on Android.

## Report

Show me the exported card and the small version. Say which cases you tried, which buttons you clicked, and what needs a real phone.
