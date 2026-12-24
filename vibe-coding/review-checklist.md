# Review checklist: after each AI change

Use this for every feature or change. It works for any project. Copy it into your own notes and tick the items as you go.

## 1. Before starting a feature

- [ ] I can describe what I want in one precise sentence: "add X that does Y when Z happens."
- [ ] The feature is small enough to verify on its own.
- [ ] I have a rollback point (a commit or a saved copy) before this change.

**How small is small enough?**

- Good scope: "Add a save button that stores the form data locally."
- Too big: "Add user accounts with login, profile editing, and settings."
- Rule of thumb: if you cannot test it in about 10 minutes after the AI builds it, split it into smaller prompts.

## 2. After the AI makes a change

- [ ] I ran or tested the app. I did not assume it works because the AI said so.
- [ ] I looked at every changed file, not only the one I expected.
- [ ] I can explain in plain English what changed and why.
- [ ] Nothing in the explanation sounded illogical or suspicious. Trust that feeling.
- [ ] No secrets (keys, passwords, tokens) appear in the code.

**If something feels off but you cannot tell why:**

- Option A: ask "explain this change like I'm not a programmer."
- Option B: ask "what could go wrong with this approach?"
- Option C: revert and ask for a simpler version of the same feature.

Pick A if you are curious. Pick C if you are not confident in what was done.

## 3. Testing

- [ ] The tests cover edge cases, not only the happy path.
- [ ] I understand roughly what each test checks, including the AI-written ones.
- [ ] I run the tests after every meaningful change, not only at the end.

**What counts as an edge case:**

- Empty input (a blank field, an empty list).
- Maximum or extreme values (a huge number, very long text).
- Wrong type (letters where numbers are expected).
- Repeated actions (double-tapping submit, adding the same item twice).

Tip: ask the AI "what edge cases are missing from this test file?" It is usually good at listing them, even if it did not write them unprompted.

## 4. When something breaks

- [ ] I guessed the cause in one sentence before pasting the error. See the [test-failure method](test-failure-method.md).
- [ ] I recognize the error type (missing value, index out of range, type mismatch).
- [ ] I included my guess when asking for a fix.
- [ ] I understand why it broke after the fix, not only that it is fixed now.

**Choosing a response:**

- Quick, low-risk bug (a typo, an obvious crash): paste the error with your guess, let the AI fix it, then verify.
- Recurring bug (it breaks differently each time): ask the AI to explain the structure around that feature before fixing it again.
- Bug you cannot explain even after the fix: do not move on yet. Ask "explain this fix as if you were teaching me," then re-test manually with 2–3 variations.

## 5. Architecture (check periodically, not every change)

- [ ] I roughly know how the pieces connect (which file or screen talks to which).
- [ ] When I am lost, I ask the AI to explain the structure instead of guessing where to edit.
- [ ] I could navigate the project after a month away.

Tip: periodically ask for a one-paragraph architecture summary of the whole project. Compare it with your own picture. The gaps are your blind spots.

## 6. Red flags: stop and dig deeper

- The AI says "this should work" with no explanation.
- The AI suggests disabling a security check, a warning, or a test "to make it easier."
- A fix works, but you cannot explain what was actually wrong.
- You have accepted three or more changes in a row without testing in between.

## Rule of thumb

For your last change, you should be able to answer, in your own words: what should happen, what actually happened, and why. If you can only say "the AI fixed it," slow down on that change.
