---
name: web-performance
description: Keeps web pages fast and passing Lighthouse, covering Core Web Vitals (LCP, INP, CLS), how to load images, fonts, and scripts, and how to run and read a Lighthouse audit. Use when building a new page or site, adding images, fonts, or third-party scripts, or when asked about page speed, Lighthouse, or Core Web Vitals. Not for accessibility testing or search metadata, which are the web-accessibility and web-seo skills.
---

# Web performance

The goal is a page that loads fast and stays stable for real visitors. Lighthouse is how you check that, not the goal itself. Hold the numbers below and do not chase a score of 100.

## Build it fast from the start

These are the choices that decide the numbers.

1. **Send HTML.** Render content on the server or at build time. Use client-side rendering only for an app that needs it. A page of content does not.
2. **The largest image above the fold** is an `<img>` in the HTML with `width`, `height`, and `fetchpriority="high"`. Never put `loading="lazy"` on it. If it has to be a CSS background, preload it.
3. **Every other image** has `width` and `height`, or an `aspect-ratio`, so nothing shifts when it loads. Add `loading="lazy"` below the fold. Serve AVIF or WebP at the size it is shown, with `srcset`. Keep each image in its own file: a photo inlined as base64 delays everything after it in the HTML.
4. **Fonts.** Two families at most, in WOFF2, self-hosted or preconnected. Use `font-display: swap` with a fallback font matched by `size-adjust`, or `font-display: optional`.
5. **JavaScript.** Ship as little as the page needs. About 300 KB in total is a good upper limit. Load scripts with `defer` or `type="module"`. Keep third-party scripts out of the `<head>`.
6. **Reserve space** for anything that arrives late: embeds, banners, ads. Never insert content above content that is already on screen.
7. **Animate** `transform` and `opacity` only. Animating size or position causes layout shifts.
8. **Handlers.** Update the screen first, then do the heavy work. Break up long tasks with `await scheduler.yield()`.

## Measure it

Measure a production build served locally, not the dev server. Lighthouse needs Node 22 or later and an installed Chrome.

```sh
npx -y lighthouse@13 http://localhost:3000/ --quiet --chrome-flags="--headless" \
  --only-categories=performance,accessibility,best-practices,seo \
  --output=json --output-path=./lighthouse.json
```

The report is too large to read whole. Print the parts that matter:

```sh
node -e 'const r=require("./lighthouse.json"),a=r.audits;for(const[k,c]of Object.entries(r.categories))console.log(k,Math.round(c.score*100));for(const m of["largest-contentful-paint","cumulative-layout-shift","total-blocking-time"])console.log(m,a[m].displayValue);for(const c of Object.values(r.categories))for(const f of c.auditRefs){const x=a[f.id];if(x.score!==null&&x.score<0.9&&!f.acronym)console.log("FAIL",f.id,"|",x.title)}'
```

Run every page that has its own layout. Delete `lighthouse.json` when you are done, or keep it out of git. If the command cannot run, for example because a sandbox blocks the download, ask me to allow it and say the page was not measured.

## The pass bar

| Measure | Hold |
|---|---|
| Largest Contentful Paint (LCP) | 2.5 s or less |
| Cumulative Layout Shift (CLS) | 0.1 or less |
| Total Blocking Time (TBT) | 200 ms or less |
| Accessibility, best practices, SEO | No failed audit |
| Performance score | 90 or more. Not 100. |

- One run is noisy. When a number sits near its limit, run five times and use the median.
- Fix failed audits first, then the metric that misses by the most. Measure again after each fix.

## Read the result honestly

- **Lighthouse is a lab test on one machine.** Search ranking uses Core Web Vitals from real Chrome users, and a small site often has too few visitors to have that data. A good lab result is the best evidence available, not proof.
- **Lighthouse cannot measure INP,** the delay after a tap or click, because nobody interacts during the test. TBT stands in for it. For a page with heavy interaction, also try the interaction in a browser.
- **An accessibility score of 100 means the automated checks passed.** It does not mean the page is accessible. Use the web-accessibility skill for that.
- **Never say a metric passes or fails without a measurement.** Report the numbers, the command, and whether you measured a build or the dev server.
