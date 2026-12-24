---
name: web-accessibility
description: Makes web UI accessible to WCAG 2.2 AA and verifies it, covering semantic HTML, names and labels, contrast, keyboard use, focus, forms and errors, dialogs, and motion, plus an automated scan and the manual checks a scan cannot do. Use when building or changing any web page, form, or interactive component, and when asked to audit, test, or fix accessibility, even when the user only says "build a sign-up form". Not for visual design choices or page speed, which are the web-design and web-performance skills.
---

# Web accessibility

The target is WCAG 2.2 level AA. Build to the rules below, then check the page. A scan alone proves little, so the check has two parts.

## Build it accessible

The order follows how often real pages fail.

1. **Use the native element.** `<button>`, `<a href>`, `<input>`, `<select>`, `<dialog>`, `<details>`. Never a `<div>` or `<span>` with a click handler. Add ARIA only when no native element does the job. No ARIA is better than wrong ARIA, and a `role` is a promise to supply the keyboard behavior that goes with it.
2. **Contrast.** Text is at least 4.5 to 1 against its background. Large text (24 px, or 18.66 px bold) is at least 3 to 1. So are control borders, icons that carry meaning, and focus rings. Calculate the ratio. Do not judge it by eye.
3. **Name everything.** Every image has `alt`: what it shows or does, or `alt=""` when it is decoration. An icon-only button or link gets an `aria-label`. Link text says where the link goes, never "click here".
4. **Label every field.** Each input has a visible `<label for>`. A placeholder is not a label. Group radio buttons and checkboxes in a `<fieldset>` with a `<legend>`. Set `autocomplete` on name, email, password, and address fields.
5. **Keyboard.** Everything works with Tab, Shift+Tab, Enter, Space, Escape, and the arrow keys. Tab order follows the visual order. Never use a positive `tabindex`. Focus never gets stuck.
6. **Focus you can see.** Never remove an outline without a replacement in `:focus-visible`. A sticky header or footer must not cover the focused element.
7. **Structure.** `lang` on `<html>`. A `<title>` that names the page. One `<h1>`, then headings in order with no skipped level. `<header>`, `<nav>`, `<main>`, and `<footer>` around all content. A skip link to `<main>` when navigation comes first.
8. **Errors.** Put the message in text next to its field. Tie it to the field with `aria-describedby` and set `aria-invalid="true"`. Say how to fix the problem. Never signal an error with color alone. On submit, move focus to the first invalid field.
9. **Target size.** Every control is at least 24 by 24 CSS px, or has that much clear space around it.
10. **Zoom and reflow.** The page works at 320 px wide with no horizontal scroll and at 200 percent zoom. Size text in `rem`. Never set `user-scalable=no` or `maximum-scale`.
11. **Dialogs.** Use `<dialog>` with `showModal()`. Focus moves into the dialog, Escape closes it, and focus returns to the control that opened it.
12. **Motion.** Honor `prefers-reduced-motion`. Anything that moves for more than 5 seconds has a pause control. Nothing flashes more than 3 times a second.
13. **Status messages.** Announce results that arrive without a page load ("Saved", "3 results") in an element with `role="status"`, without moving focus.

## Check it

### 1. Run the scan

Serve the page or pass a file path:

```sh
npx -y pa11y@10 --runner axe --runner htmlcs --standard WCAG2AA http://localhost:3000
```

- It runs two rule sets, because each catches what the other misses. It exits with code 2 when it finds errors.
- If it cannot find Chrome, point it at the installed browser and run it again. On macOS:
  `export PUPPETEER_EXECUTABLE_PATH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"`
- Scan every page and every state that has its own markup: the open menu, the open dialog, the form showing errors.
- Fix every error and run it again until it is clean. Fix the markup. Never silence a rule or hide an element from the scan.
- If you are sure an error is a false positive, leave the markup alone and list the error under Flagged with your reason.
- If the command cannot run, for example because a sandbox blocks the download, ask me to allow it. If you used another scanner or none, say so.

### 2. Do what the scan cannot

A clean scan is not a pass. Scanners find well under half of real barriers, and they accept `alt="image"` and a field named only by its placeholder. Open the page in a browser, as the browser-check skill describes, and do these:

- **Keyboard walk.** Tab through the whole page. Every control is reachable, in order, with a visible focus ring. Operate each one with the keyboard alone.
- **Names.** Read the accessibility tree. Each control and image has a name that would make sense read aloud with no screen to look at.
- **Reflow.** Set the viewport to 320 px wide. Nothing is cut off and nothing scrolls sideways.
- **Reduced motion.** Turn on the reduced motion setting and confirm animation stops or calms.
- **Dialogs and menus.** Open each one, press Escape, and confirm focus returns to the control that opened it.

## Report

Sort what you found into three groups, and never claim a page is accessible on the scan alone:

- **Verified:** what you ran and the result, such as "pa11y: 0 errors on 3 pages" or "keyboard walk: 14 controls, all reachable".
- **Flagged:** what looks wrong and needs my judgment.
- **Not checked:** what needs a person, such as real screen reader output, whether alt text carries the right meaning, and captions. Say so if the session had no browser tool for part 2.
