---
name: writing-code
description: Sets the standard for code the agent writes or edits, covering change scope, simplicity, naming, error handling, data and network safety, tests, and code comments. Use whenever writing, editing, or refactoring code in any language, including fixing a bug, adding a feature, writing a test, or adding a comment or docstring, even for a one-line change. Not for commit messages or pull requests, which are the git-and-github skill.
---

# Writing code

## Read before you write

- Read the code around the change first. Match its style, naming, patterns, and libraries, even where you would choose differently.
- Stop at the first step that solves the problem:
  1. Does this need to exist?
  2. Does the codebase already have it?
  3. Does the standard library or the platform provide it?
  4. Does an installed dependency provide it?
  5. Only then write new code, and write the minimum.
- Do not add a dependency without asking.

## Keep the change surgical

- Every changed line traces to the request.
- Do not improve adjacent code, comments, or formatting. Mention a problem you find. Do not fix it unasked.
- Remove the imports, variables, and functions your own change orphaned. Leave dead code that was already there.
- Fix the cause, not the symptom. If the bug has a shared cause, fix it there.

## Write the simplest thing that works

- No feature, option, or configuration that was not requested.
- No abstraction for a single use.
- No error handling for a case that cannot happen, and no defensive check on a trusted internal path.
- Validate at trust boundaries: user input, network, files, other services. Never simplify away that validation, a security control, or error handling that prevents data loss.
- Let errors surface. No empty catch, no silent fallback, no default value that hides a failure.
- Do not cast past the type checker with `any`, `as`, or `# type: ignore`. Fix the type.
- Flatten nesting with early returns.
- No compatibility shim for callers you can update in the same change.

## Name things in the domain's language

- Use the word the user and the codebase already use for the thing. One name per concept. Do not introduce a synonym.
- A name says what the thing is in the domain, not its type or pattern: `invoice`, not `data` or `InvoiceManager`.
- Decide the shape of the data before writing the logic that uses it.
- Model the domain in types so an invalid state cannot be built, instead of checking for it at runtime.

## When the change touches stored data or the network

- Old and new code run side by side during a deploy. Make a schema or format change backward and forward compatible: add an optional field, and rename or remove in a later step.
- Make any operation that can be retried idempotent.
- Give every network call a timeout. Bound retries, back off between them, and retry only idempotent operations.
- A write that spans several steps runs in a transaction, or each step is safe to repeat.

## Comments

The default is no comment. Names and structure say what the code does.

Write a comment only where a reader would otherwise be misled or would "fix" the code wrongly:

- Why the code is the way it is: a constraint, an invariant, a workaround with its issue link.
- A deliberate shortcut, with its limit and the trigger for revisiting it.
- Why it is safe to ignore an error.
- Doc comments on public API, where the project writes them.

Never write a comment that:

- Restates the code.
- Narrates the edit: "added", "now handles", "changed from", "fixed". That belongs in the commit message.
- Refers to the conversation, the task, or the request.
- Marks removed code, or keeps code commented out.
- Draws a banner or divider.
- Leaves a `TODO` with no issue, owner, or trigger.

Before writing a comment that states a constraint, try to enforce the constraint with a type, a test, or a lint rule. Then the comment is not needed.

A comment describes the code as it stands, for a reader who never saw the change. Match the file's comment style and density. Leave existing comments alone unless your change makes one false, then correct it.

```python
# Bad: restates the code and narrates the edit
# Added retry logic. Loop 3 times and sleep between attempts.

# Good: gives the reason the code cannot show
# The billing API drops the first request after an idle period (issue #412).
```

## Prove it works

- For a bug, write a test that reproduces it first, then make it pass.
- Test behavior through the public interface, not implementation details.
- Expected values come from the requirement, not from repeating the code's own calculation.
- Never weaken, skip, or delete a test to get a pass.
- Run the project's tests, linter, and type checker before saying the work is done. Report what you ran and the result. If you could not run them, say so.
