---
name: browser-check
description: Explains how to open a web page in a real browser, look at it, and use it, covering which browser tool to pick, screenshots at phone and desktop widths, console errors, failed requests, clicking through controls, and keyboard use. Use when verifying UI work, when asked whether a page works, looks right, or is broken, when asked to test on mobile, or when another skill says to check the rendered page. Not for accessibility rules or speed measurements, which are the web-accessibility and web-performance skills.
---

# Browser check

Reading the code does not show whether a page works. Open it, look at it, and use it, then report what you saw.

## Pick the tool

Use the first one this session has:

1. **A browser tool already in the session.** Preview or browser tools, Claude in Chrome, `@browser` in Grok Build, `/browser` in Antigravity, or a Chrome DevTools or Playwright MCP server.
2. **A short Playwright script that drives the installed Chrome.** Nothing is downloaded:
   - In a temp folder, run `npm install playwright-core`, then write the script there.
   - Launch with `chromium.launch({ channel: 'chrome' })` and open each page with `browser.newPage({ viewport: { width, height } })`.
   - Listen for `console` errors, `pageerror`, `requestfailed`, and any `response` with a status of 400 or more.
3. **Headless Chrome from the shell, for a desktop screenshot only:**
   `"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --hide-scrollbars --virtual-time-budget=5000 --window-size=1280,800 --screenshot=/tmp/shot.png "$URL"`
   It cannot click or type. It also cannot lay out a page narrower than 500 px: a 375 px screenshot from it is a cropped 500 px layout, so never use it to judge a phone layout.

If none of these can run, say the page was not checked. Do not report a check you did not do.

## Open the page properly

- **Serve it over http.** A `file://` page breaks relative requests and hides real 404s. Use the project's dev server, or `python3 -m http.server` on a free port.
- **Confirm you are looking at the right page.** A server left over from earlier may hold the port. Check the title or a known heading.
- **Wait until the page settles** before you look: network idle, or the element you expect is visible.
- **Stop any server you started** when you are done.

## What to check, in order

1. **Console.** No errors on load.
2. **Requests.** Nothing fails or returns 400 or above: images, scripts, fonts, API calls.
3. **Layout at 375 px and 1280 px wide.** Take a screenshot at each and look at it. Take one screen at a time: a full-page capture of a long page shrinks until it is unreadable.
4. **Sideways scroll.** `document.documentElement.scrollWidth > innerWidth` must be false at both widths.
5. **Every control.** Click each button, link, and menu. Fill in and submit each form, once with valid input and once with bad input. Read the console again after each action.
6. **Keyboard.** Press Tab through the page. Each stop is visible and in order.

Two things fool a check that only reads the page structure:

- A control pushed off screen still shows up in the accessibility tree as normal. Check its position, or look at the screenshot.
- An action that fails silently leaves no visible change. After each click or submit, confirm that something changed.

## Report

- What you opened, with which tool, at which widths.
- What is broken, each with where it shows and what you saw: the error text, the failed URL, the screenshot.
- What works.
- What you did not check, such as other browsers, a real phone, or a backend that was not running.
