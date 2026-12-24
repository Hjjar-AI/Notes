# Test-failure method: guess before you paste

When a test fails or the app crashes, spend one minute guessing the cause before you ask the AI for a fix. A wrong guess still trains pattern recognition. A right guess lets you check whether the AI's explanation matches a real cause.

## The three-step guess

1. **What was it checking?** Read the test name.
2. **What does the mismatch tell me?** Compare the expected and actual values.
3. **One-sentence guess.** Write it down.

### Worked example

The failure:

```
AssertionError: expected <5> but was <4>
at CartTotalTest.testAddingThreeItems
```

1. The test name says "adding three items," so it checks that a shopping cart has the right count or total after items are added.
2. It expected 5 and got 4. That is an off-by-one difference: something is not being counted, or one item was dropped.
3. Guess: "The cart may not count the last item added, or a loop has an off-by-one error."

Then paste the error with your guess: "I think it is not counting the last item. Can you check that?" This usually gets a faster fix, and it lets you check that the explanation matches a real cause.

You do not need to be right. Two things happen either way: you start recognizing patterns (off-by-one, missing value, index errors) across different bugs, and the AI gets a useful hypothesis to test.

## Error types to recognize

| Message (examples) | What it means | Everyday comparison |
| --- | --- | --- |
| `NullPointerException`, "null" | The code used something that does not exist yet. | Trying to read a text message that was never loaded. |
| `IndexOutOfBounds`, "index out of range" | The code asked for item #10 of a 5-item list. | Asking for seat 50 on a 30-seat bus. |
| `AssertionError`, "expected X but was Y" | A test's check failed because a value differs. | A receipt total that does not match the items. |
| "Type mismatch", "cannot convert" | A value of one kind was used where another was expected. | Writing a word where a number belongs on a form. |
| Compilation error | The code cannot be built, so nothing runs yet. | A sentence the grammar checker rejects. |
| Emulator or device error | The test device is the problem, not necessarily the code. | The test machine is broken, not the product. |

## Categories and first checks

- **Compilation error:** read the first error. It names a file and a line. Fix that one first, because later errors often disappear with it.
- **Assertion failure:** compare expected and actual. Ask which input would produce that difference.
- **Crash with a stack trace:** the top line names the exception type. Find the first line that points to your own code. That is usually where to look.
- **Emulator or device error:** confirm the emulator or device starts and is the expected version before blaming the code.
- **Intermittent failure:** it fails sometimes. Run it again and note the conditions. Do not "fix" it until you can reproduce it.

## Choosing a response

- Quick, low-risk: paste the error with your guess, then verify the fix.
- Recurring (breaks differently each time): ask for an explanation of the structure around that feature before fixing it again.
- Unexplained after the fix: do not move on. Ask for the fix to be explained as if teaching, then test 2–3 variations by hand.

## When a test passes but you doubt it

Ask: which input would break this, and is that input tested? Compare with the edge-case list in the [review checklist](review-checklist.md#3-testing).

## Practice

Next time a test fails, write the three-step guess before you paste anything. After a few weeks, compare your guesses with the real causes. The gap between them shows what to study next.
