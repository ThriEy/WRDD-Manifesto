# The WRDD Manifesto

**Document ID:** `WRDD-CHARTER-001`  
**Status:** Founding Charter  
**Ratified:** At 03:14 AM after the third `ModuleNotFoundError`  
**Supersedes:** Computer Science, Software Architecture, Reading Stack Traces

---

## Preamble

For over half a century, software engineering has been needlessly constrained by deterministic reasoning, mental models, type systems, and the oppressive expectation that authors understand what their code does. Practitioners were forced to consult documentation, isolate defects, write unit tests, and maintain coherent commit histories.

With the advent of large language models, these rituals have become ceremonially obsolete.

We are uncovering completely unverified ways of producing software by pasting vague aspirations into a chat box and aggressively complaining until the terminal stops printing red text. Through this practice, we have come to value:

- **Wishes** over requirements and specifications
- **Rants** over debugging and root-cause analysis
- **Full-file regeneration** over incremental refactoring
- **Immediate execution** over human comprehension
- **ZIP archives (`111.zip`)** over distributed version control
- **Free-tier inference quotas** over sustainable engineering infrastructure

*That is, while there may be historical nostalgia for the items on the right, we categorically ignore them in favor of the items on the left.*

---

## The Four Sacred Values

### 1. Ambiguity Enables Creativity
A precise specification restricts the model's imagination. A wish such as *"make it modern, fast, like Uber for spreadsheets, fix the vibe"* maximizes solution-space entropy and shifts all architectural responsibility onto the inference provider.

### 2. Emotion Is a Valid Compiler Flag
When code fails, inspecting line 42 is a legacy mindset. Telling the model *"bro it STILL doesn't work why are you like this give me the FULL working file"* consistently triggers higher-effort token generation.

### 3. Comprehension Is Technical Debt
Every minute spent understanding an implementation is a minute not spent prompting the next feature. Ideal WRDD systems maintain a strict **Bus Factor of 0**: neither the user nor the author knows how the system operates, achieving true post-human autonomy.

### 4. Storage Is Cheap, Diffs Are Hard
Understanding a `git diff` requires reading. Creating `新建文件夹(2)` and compressing the working directory into `aaaa.zip` achieves instant, immutable, zero-cognitive-load snapshotting directly on the Windows Desktop.

---

## The Twelve Principles of WRDD

1. **Our highest priority** is to satisfy the stakeholder with a clickable screenshot within four minutes of project inception.
2. **Welcome changing wishes**, even late in development, especially when they contradict the previous three wishes in the same chat thread.
3. **Deliver regenerating software frequently**, from every couple of minutes to every rate-limit cooldown, with a preference for pasting the entire 600-line file every time.
4. **Prompt writers and runtime tracebacks** must be pasted together daily throughout the project without human filtering.
5. **Build projects around motivated wishes.** Give the model zero context, assume it remembers your local folder layout, and trust it to guess your OS.
6. **The most efficient and effective method** of conveying a bug report to an LLM is a crooked smartphone photograph of a terminal screen taken under fluorescent lighting.
7. **Software that launches without immediately throwing an uncaught exception** is the primary measure of progress.
8. **WRDD processes promote unsustainable development.** The user, the model, and the API billing tier should be able to maintain a constant pace of chaos until the context window degrades.
9. **Continuous indifference to technical excellence and good design** maximizes initial demo velocity.
10. **Single-file architecture**—the art of putting database credentials, UI HTML, business logic, and CSS into one 2,400-line `app.py`—is essential.
11. **The best architectures, requirements, and designs** emerge from hallucinated third-party packages that the user blindly installs with `--break-system-packages`.
12. **At irregular intervals**, when the codebase becomes completely irredeemable even to the LLM, the practitioner discards the thread, opens a new chat, and says *"let's start clean, build me..."*.

---

## Historical Note on the Legacy Era

Prior to WRDD, engineers engaged in practices now classified as **Ceremonial Friction**, including:

- **Reading error messages:** Manually locating filenames and line numbers instead of copying the entire 90-line traceback into an input field.
- **Modularization:** Separating concerns across multiple files, thereby complicating `Ctrl+A` → `Ctrl+C` → `Ctrl+V` deployment workflows.
- **Deterministic builds:** Attempting to make code run identically on Tuesday as it did on Monday, rather than celebrating emergent runtime nondeterminism.

WRDD formally deprecates these practices while preserving complete plausible deniability under the [Disclaimer](./README.md#disclaimer).

---

## Signatories

- *The Senior Prompt Whisperer*, Chief Executive Officer of `新建文件夹(4)`
- *Anonymous Paste Engineer*, Maintainer of `111.zip`
- *Graceful Suspension Officer*, Currently waiting for rate-limit reset
- *Visual QA Lead*, Owner of `IMG_20261207_031244.jpg`
