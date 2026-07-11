# Editorial Review: Chapter 1 — How Python Runs Your Program
**Document Version:** 2.0.0
**Date:** July 3, 2026
**Target Chapter:** `foundations/01_how_python_runs.qmd`
**Reviewer Persona:** Adversarial Beginner Coder ("I will run every snippet and get angry when reality disagrees with the text")
**Status:** Under Review (Action Required)
**Predecessor:** `chapter_01_review_v1.0.md`

---

## 📋 Executive Summary

The chapter is in much better shape than v1.0: the **locker-vs-reference contradiction is resolved** (slots now hold arrows), the **constant-folding trap** is explained, the **`getrefcount` baseline** is caveated, and Exercise 4 has a real hint. I re-read those and they hold up.

This pass finds a different class of problem: **the text describes an idealized interpreter, but the beginner runs Python 3.12 and sees something else.** The gaps are all "I typed exactly what you showed and got a different result":

1. The `dis` output the reader actually sees does **not** match the tidy four-bullet list (there's a `RESUME`, offsets, and arg columns).
2. The chapter claims running a file caches `__pycache__/*.pyc` — but **the script you run directly is never cached**; only imports are.
3. The reference-count **visualization fakes its most important data point** (the "freed → 0" moment is a hardcoded literal, and `target` is never actually deleted).
4. **Exercise 1** tells the reader to compare a loop with a list comprehension — but on **Python 3.12+ comprehensions are inlined**, so the comparison they're told to expect doesn't exist anymore.

None of these are *wrong physics* — they're places where a hands-on beginner's terminal contradicts the page, which is exactly what erodes trust.

Severity legend: 🔴 breaks trust / reproducible confusion · 🟡 will mislead some readers · 🟢 polish.

---

## 🔍 Detailed Critiques

### 🔴 1. The `dis` output doesn't match the bullet list (§ Source → bytecode)

*   **The text** lists four clean bullets: `LOAD_FAST a/b`, `BINARY_OP +`, `STORE_FAST total`, `LOAD_FAST total / RETURN_VALUE`.
*   **What the beginner actually sees** (verified, CPython 3.12.3):

    ```
      3           0 RESUME                   0
      4           2 LOAD_FAST                0 (a)
                  4 LOAD_FAST                1 (b)
                  6 BINARY_OP                0 (+)
                 10 STORE_FAST               2 (total)
      5          12 LOAD_FAST                2 (total)
                 14 RETURN_VALUE
    ```
*   **The Beginner's Grievance:** "What is `RESUME 0`? You never mentioned it. What are those two numbers before each opcode? Why does `BINARY_OP` have a `0` and then `(+)`? Your bullets are lying by omission." The first line of real output is an opcode the chapter never names — a bad first impression for the very first disassembly in the book.
*   **Recommendation:** Add a 3-line "how to read this" note immediately after the cell: (a) the leftmost number is the **source line**, the next is the **byte offset** (the program counter's actual values — a nice callback), the name is the opcode, and the parenthetical is the human-readable arg; (b) one sentence on `RESUME` ("a bookkeeping no-op CPython 3.11+ puts at the start of every function; ignore it"). Otherwise the reader's first real output feels like a trap.

### 🔴 2. `__pycache__` is not created for the script you run (§ Source → bytecode)

*   **The text:** *"The compile happens once; the result is cached in `__pycache__/*.pyc` so re-runs skip it."*
*   **The Beginner's Grievance:** "I ran `python script.py` twice and there is **no** `__pycache__` folder. Is my Python broken?" — verified: running a file directly as `__main__` produces no `.pyc`; the folder only appears for **imported** modules.

    ```
    $ python pcdemo/main.py       →  (no __pycache__)
    $ python main2.py             →  import helper  →  __pycache__/helper.cpython-312.pyc
    ```
*   **Recommendation:** Qualify the sentence: *"…cached in `__pycache__/*.pyc` **for modules you `import`**, so re-runs skip re-compiling them. (The top-level script you launch directly runs as `__main__` and is **not** cached — only its imports are.)"* This is a famous beginner head-scratcher; naming it builds trust instead of eroding it.

### 🟡 3. The reference-count visualization fabricates its climax (§ Visualization) — ✅ RESOLVED (section removed 2026-07-03)

> **Resolution:** The standalone matplotlib visualization section was **deleted** rather than fixed. Rationale: it was redundant with the numeric refcount demo above it, visualized nothing spatial (just an integer staircase), and carried the fabricated data point below. The reference-counting *concept* section was kept (it's load-bearing for the threading/GIL chapters). This finding is closed; the original write-up is retained below for the record.

*   **The code** builds `steps`/`counts` from real `sys.getrefcount(target) - 1` calls… except the final, most important point:

    ```python
    note("del target → 0 (freed)", 0)   # <-- a hardcoded literal, not a measurement
    ```
    `target` is **never actually `del`'d** in the code, and the "0" is asserted, not observed. The whole section is titled *"the clearest way to **see** memory management"* — but the one moment that matters (the drop to zero / the free) is drawn, not demonstrated.
*   **The Beginner's Grievance:** "You told me to distrust hand-waving, then the graph's punchline is a fake data point. How do I know it *actually* hits zero and frees?" (This is the same honesty standard v1.0 applied to the `257` example.)
*   **Why it's only 🟡:** you genuinely *can't* call `getrefcount(target)` after `del target` — the name is gone. So the fix is to **prove the free a different way**, not to measure a count of zero.
*   **Recommendation:** Switch `object()` (which can't be weak-referenced) to a tiny class and use a `weakref` callback (or `__del__`) to *observe* the actual reclamation, so the final point is real:

    ```python
    import weakref
    class Tracked: pass
    freed_flag = []
    target = Tracked()
    weakref.ref(target, lambda _: freed_flag.append(True))
    # ... bind b, c, d; del them; record real counts ...
    del target
    print("actually freed the instant the last name went:", freed_flag == [True])
    ```
    Then the "→ 0 (freed)" marker is backed by an observed event, not a literal.

### 🟡 4. Exercise 1's comprehension comparison is a 3.12 landmine (§ Exercises)

*   **The task:** *"Then disassemble a function using a list comprehension instead and compare."* The implied payoff (true on Python ≤3.11) is "a comprehension gets its **own code object** / a `MAKE_FUNCTION`."
*   **What the beginner on 3.12 sees** (verified): the comprehension is **inlined** — `LOAD_FAST_AND_CLEAR`, `FOR_ITER` appear *directly* in the function; **no separate code object, no `MAKE_FUNCTION`.** The comparison the exercise sets up simply isn't there anymore.
*   **The Beginner's Grievance:** "I disassembled both and they look basically the same. What was I supposed to 'compare'? Did I do it wrong?"
*   **Recommendation:** Make the exercise version-aware. Either (a) drop the comprehension half and keep the `FOR_ITER`/jump-back hunt (which is stable), or (b) add a note: *"On Python 3.12+, comprehensions are **inlined** into the enclosing function — you'll see the loop opcodes appear directly, not a separate code object as older tutorials show. That inlining is itself the thing to notice."*

### 🟢 5. Two names for one thing: "working stack" vs "operand stack"

*   §"Source → bytecode" says bytecodes "push … onto a **working stack**"; §"The interpreter is a loop" introduces the **operand stack**. A beginner doesn't know these are the same object.
*   **Recommendation:** In the first bullet list, call it "a working stack (the **operand stack**, which the next section unpacks)" — one parenthetical stitches them together.

### 🟢 6. The animation shows *values* on the plates, but the text now says *arrows*

*   After the v1.0 fix, the operand-stack prose speaks of arrows/address cards. The embedded `operand_stack.mp4` still shows plates labelled `a`, `b`, `a + b` (the values).
*   **The Beginner's Grievance (mild):** "The video shows the numbers sitting on the stack, but the text right below insists the stack holds arrows, not objects. Which is it?"
*   **Recommendation:** Low priority. Either relabel the plates to `→a`, `→b`, `→(a+b)` to match, or add one caption clause: *"each plate is really an **arrow** to the object, drawn with its value for readability."*

### 🟢 7. `class Node: pass` then `a.partner = b` — where did `partner` come from? (§ memory / Exercise 4)

*   A beginner who thinks classes must declare their fields will be puzzled that `partner` is assignable on an empty class.
*   **Recommendation:** One inline aside the first time it appears: *"(Python lets you attach new attributes to an instance on the fly — `partner` doesn't need to be declared in the class.)"*

---

## 🧪 Verification Log (so these aren't just assertions)

| # | Claim | How checked | Result |
|---|-------|-------------|--------|
| 1 | Real `dis` has `RESUME` + columns | `dis.dis(add)` on 3.12.3 | ✅ `RESUME 0` present; offsets shown |
| 2 | Main script isn't cached | ran `main.py` directly vs `import helper` | ✅ no `__pycache__` for main; `.pyc` only for the import |
| 3 | Viz final point is fake | read the source | ✅ `note("… (freed)", 0)` is a literal; `target` never `del`'d |
| 4 | Comprehension inlined on 3.12 | `dis.dis` of a comprehension fn | ✅ inlined; no separate code object / `MAKE_FUNCTION` |
| — | `gc.collect()` cycle count | ran the cycle demo | returns `2` in a clean process (robust — **no change needed**) |

Environment: CPython **3.12.3**, Linux x86-64 — the same interpreter the book renders under.

---

## 🛠️ Suggested Fix Order

1. **#2 `__pycache__` qualifier** — one sentence, removes a classic "is my Python broken?" moment.
2. **#1 "how to read `dis`" note** — protects the reader's *first* disassembly.
3. **#3 honest visualization** — small code change, but it's the section literally titled "see it."
4. **#4 Exercise 1 version note** — one sentence, prevents a dead-end.
5. **#5–#7 polish** — parentheticals, do in one pass.

All are additive or one-line qualifiers; none require restructuring. Recommend applying #1–#4 before the chapter is considered reader-ready.
