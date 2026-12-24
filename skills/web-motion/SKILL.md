---
name: web-motion
description: Sets how animation and transitions are added to web UI, covering when to animate, duration, easing, which CSS properties to animate, elements entering and leaving, and reduced motion. Use when adding, changing, or reviewing any animation, transition, hover or press effect, scroll effect, or page transition, even when the user only says "make it feel alive" or "add some polish". Not for the overall visual direction, which is the web-design skill.
---

# Web motion

Motion shows cause and effect. If an animation does not tell the user what just happened, where something went, or where to look, leave it out.

## When to animate

Animate these:

- **Feedback.** A press, a toggle, or a hover registered.
- **A change the user caused.** Something opened, closed, expanded, moved, appeared, or was removed. Show where it came from or where it went.
- **One moment of attention.** At most one authored entrance per page.

Do not animate these:

- An action triggered from the keyboard, or one a person repeats all day.
- Something the user did not cause, apart from that one entrance.
- Content that has to be read. It is visible without any animation running. Never leave content at `opacity: 0` waiting for a scroll script, and never fade in the largest element at the top of the page.

## How long

| Change | Duration |
|---|---|
| Press, hover, toggle | 100 to 150 ms |
| Tooltip, dropdown, popover | 150 to 250 ms |
| Modal, drawer, panel | 200 to 300 ms |
| Leaving | About 20 percent shorter than entering |
| Upper limit | 500 ms. The one authored entrance may run to 800 ms. |

Animations are far more often too long than too short. When in doubt, shorten it.

## Easing

- **Entering, or answering an action:** ease-out, `cubic-bezier(0.23, 1, 0.32, 1)`.
- **Moving or changing shape on screen:** ease-in-out, `cubic-bezier(0.77, 0, 0.175, 1)`.
- **Never `ease-in` for interface motion.** It starts slowly, so the interface feels late. Use `linear` only for constant motion, such as a progress bar or a scroll-linked effect.
- **No bounce or overshoot,** except on something the user is dragging.

## What to animate

- **Only `transform` and `opacity`.** Never `width`, `height`, `top`, `left`, `margin`, or `padding`. Never `transition: all`: name each property.
- **Height to auto:** animate `grid-template-rows` from `0fr` to `1fr` on a wrapper.
- **Entering the page:** `@starting-style`. **Leaving:** `transition: display 200ms allow-discrete` with the opacity transition.
- **Use a transition, not keyframes, for anything a user can toggle quickly.** A transition changes direction midway. Keyframes restart.
- **Start from `scale(0.95)` with opacity, never from `scale(0)`.** A press goes to `scale(0.97)`.
- **A popover grows from its trigger:** set `transform-origin` to the side it opens from. A modal stays centered.
- **Stagger only a real list,** 30 to 80 ms apart, and keep the whole sequence under the upper limit.
- **Put hover effects inside `@media (hover: hover) and (pointer: fine)`** so they do not stick on touch screens.

## Reduced motion

Inside `@media (prefers-reduced-motion: reduce)`:

- Replace movement with a short fade or an instant change. Keep the feedback, drop the travel.
- Remove parallax, zooming, spinning, and large slides entirely. These are what make people ill.

Anything that moves on its own for more than 5 seconds needs a pause control. Nothing flashes more than 3 times a second.

## Defaults to catch

These appear when nobody chose the motion. Each needs a reason from this page.

- A fade and slide up on every section as it scrolls into view.
- A hover lift on every card.
- Bounce easing, pulsing dots, a marquee, any `infinite` animation that is not a loading indicator.
- A staggered entrance on everything.

## Check it

Open the page in a browser. The browser-check skill says how.

1. Trigger each animation and watch it once.
2. Toggle each control quickly. It reverses cleanly without jumping.
3. Turn on reduced motion and confirm travel is gone and feedback remains.
4. Report what you animated and why, what you checked, and what you could not check.
