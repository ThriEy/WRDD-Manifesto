# WRDD Technical Specification

**Document ID:** `WRDD-STD-101`  
**Version:** `1.0.0-final-final-v2`  
**Category:** Standards Track  
**Maintainer:** WRDD Working Group on Unverified Systems

---

## Abstract

This document defines the normative execution model, artifact lifecycle, version control semantics, rant escalation protocol, and conformance criteria for **Wish & Rant-Driven Development (WRDD)**. Compliance with this specification guarantees rapid initial demonstration capability alongside asymptotic unmaintainability.

---

## 1. Conformance & Normative Language

The key words **"MUST"**, **"MUST NOT"**, **"REQUIRED"**, **"SHALL"**, **"SHALL NOT"**, **"SHOULD"**, **"SHOULD NOT"**, **"RECOMMENDED"**, **"MAY"**, and **"OPTIONAL"** in this document are to be interpreted as described in RFC 2119—except when ignored by the language model during generation.

### 1.1 Conformance Profiles

| Profile | Description | Required Tooling |
|---|---|---|
| **WRDD-L0 (Manual Vibe)** | Operator manually copies code blocks from chat web UI into Notepad and runs them locally. | Browser, Notepad, `Ctrl+C`, `Ctrl+V` |
| **WRDD-L1 (Blind Apply)** | Operator accepts all generated diffs without reading any line of source code. | Any AI IDE, Trust |
| **WRDD-L2 (Autonomous Rant)** | Automated wrapper feeds `stderr` directly back into the LLM prefixed with `"fix it"` until exit code `0` or API quota exhaustion. | Wrapper loop, Credit card or free tier |

---

## 2. Normative Terminology

- **Wish ($W$):** An underspecified, emotionally aspirational natural-language utterance describing desired software behavior without specifying inputs, outputs, edge cases, or constraints.
- **Oracle ($\mathcal{M}$):** A non-deterministic autoregressive token generator treated as an infallible systems architect.
- **Rant ($R$):** A corrective input supplied to $\mathcal{M}$ following runtime failure, characterized by minimal diagnostic precision and elevated emotional urgency.
- **Single-File Monolith:** The canonical architectural unit of WRDD. All application code SHOULD reside within a single source file (e.g., `app.py` or `index.html`) so that full-file regeneration remains a single `Ctrl+A` operation.
- **Snapshot Archive:** A compressed archive (`.zip`) created on the Desktop immediately prior to or following a risky rant, named using non-descriptive alphanumeric tokens (e.g., `111.zip`, `aaaa.zip`).
- **Graceful Suspension State:** A mandatory idle phase entered when $\mathcal{M}$ returns `HTTP 429 Too Many Requests`, `503 Service Unavailable`, or free daily quota exhaustion.

---

## 3. Lifecycle State Machine

A WRDD development cycle MUST adhere to the following state transition graph:

```mermaid
stateDiagram-v2
    [*] --> WISH
    WISH --> GENERATE: Submit vague prompt
    GENERATE --> GRACEFUL_SUSPENSION: LLM unavailable / 429
    GRACEFUL_SUSPENSION --> GENERATE: Quota resets
    GENERATE --> COPY_PASTE: Overwrite single file
    COPY_PASTE --> EXECUTE: Run on Desktop
    EXECUTE --> RANT: Crash / Trace / Weird UI
    RANT --> REGENERATE: Paste error or photo
    REGENERATE --> COPY_PASTE: Full file output
    EXECUTE --> ZIP_SNAPSHOT: Runs for 5 seconds
    ZIP_SNAPSHOT --> WISH: New contradictory wish
```

### 3.1 State Invariants

1. **WISH → GENERATE:** The operator MUST NOT draw architecture diagrams, define schemas, or consult API documentation prior to issuing $W$.
2. **COPY_PASTE:** Operators using Notepad MUST select all (`Ctrl+A`) and overwrite the entire file. Partial patching is **DISCOURAGED** because it requires locating line numbers.
3. **EXECUTE:** Execution MUST occur directly on the host machine (preferably `C:\Users\<User>\Desktop`) without virtual environments, containers, or lockfiles.
4. **ZIP_SNAPSHOT:** Upon observing non-crashing execution, the operator SHOULD immediately archive the folder into `111.zip` or duplicate it as `新建文件夹(n)`.

---

## 4. Version Control & Branching Protocol (`WRDD-VCS-01`)

Distributed version control systems (e.g., Git) introduce unacceptable cognitive overhead (`commit`, `merge`, `rebase`). WRDD standardizes **Directory-and-Archive Versioning**.

### 4.1 Archive Naming Grammar

Snapshot archives MUST follow the informal entropy pattern:

```abnf
archive-name  = (digits / repeated-char / finality-tag) ".zip"
digits        = "111" / "123" / "666" / "999"
repeated-char = 2*8("a") / 2*8("s") / 2*8("d")
finality-tag  = "final" *( "_v" 1*DIGIT / "_fixed" / "_really_final" )
```

### 4.2 Branching via `New Folder (n)`

Parallel experimentation SHALL be conducted by copying the working directory on the Desktop, yielding canonical branch identifiers:

- `新建文件夹/` (`main`)
- `新建文件夹(2)/` (`feat/tried-to-fix-login`)
- `新建文件夹(3)/` (`hotfix/dont-delete-this-one`)

Merging branches is **NOT DEFINED** by this specification. Operators SHALL instead ask $\mathcal{M}$ to combine two pasted files into a third, larger file.

---

## 5. Rant Escalation Matrix

When `works(code)` evaluates to `False`, the operator MUST escalate along the standardized Rant Severity Tiers:

| Tier | Trigger Condition | Canonical Prompt Pattern | Expected Oracle Behavior |
|---|---|---|---|
| **Tier 1 (Polite)** | First syntax or import error | `"it says error on line 12, please fix"` | Apologizes profusely; fixes line 12; subtly breaks line 88. |
| **Tier 2 (Direct)** | Same error repeats twice | `"still broken!! give me the COMPLETE code, no placeholders!!"` | Stops omitting functions with `# ... rest of code`. |
| **Tier 3 (Existential)** | Circular bug loop (Fix A → Break B → Fix B → Break A) | `"WHY DID YOU DELETE THE BUTTON?! DON'T CHANGE ANYTHING ELSE JUST FIX THE COLOR"` | Rewrites everything from scratch using a different framework. |
| **Tier 4 (Thermonuclear)** | Context window saturation | *(Closes tab, opens new chat)* `"build me a brand new app from scratch..."` | Amnesia achieved; cycle resets to `WISH`. |

---

## 6. Definition of Done & Acceptance Testing

A WRDD deliverable achieves **Production-Ready (Allegedly)** status when ALL of the following criteria are satisfied:

1. **Launch Survival:** The application starts without throwing an uncaught exception within the first 5 seconds of execution.
2. **Happy-Path Visual Inspection:** One (1) manual click on the primary UI button produces something plausibly resembling the original wish.
3. **Zero Regression Check:** Existing features are assumed intact unless visually observed crashing during the demo.
4. **Documentation Sync:** At least one traceback or API key has been saved inside `新建文本文档.txt`.

Unit tests, integration tests, static type checking, and linters are **OUT OF SCOPE** and MUST NOT block deployment (`Ctrl+C / Ctrl+V` to production).

---

## 7. Protocol Violations

An implementation is declared **Non-Conformant** if the developer is observed performing any of the following legacy behaviors:

- Reading the official documentation of a dependency before calling it.
- Asking *"why does this work?"* after the program succeeds.
- Using `git bisect` instead of opening `111.zip`.
- Writing a `README` that accurately reflects the current directory structure.

---

## 8. Known Self-Violation & The Bootstrap Paradox

The WRDD Working Group formally discloses that the `WRDD-Manifesto` repository itself is in **Severity-0 Non-Conformance** with `WRDD-STD-101`:

| Requirement (`WRDD-STD-101`) | Observed Repository Violation |
|---|---|
| ZIP archives over version control | Hosted in a structured Git repository with meaningful commit messages |
| Single-file `New Text Document.txt` docs | Split across six cross-referenced Markdown files (`README`, `MANIFESTO`, `SPECIFICATION`, etc.) |
| Zero upfront specification | Normatively defines a lifecycle state machine and conformance levels |
| Security by Optimism | Publishes a dedicated `SECURITY.md` policy and threat model |
| Zero governance overhead | Enforces `CONTRIBUTING.md` issue templates and review criteria |

This condition is classified as the **WRDD Bootstrap Paradox**: much like compiling the first C compiler in assembly, dismantling legacy software engineering requires temporarily wielding legacy software engineering artifacts so that practitioners can locate, star, and copy-paste the standard.

Accordingly, `WRDD-Manifesto` is granted a permanent **Bootstrap Exemption**. Only [`reference-implementation/`](./reference-implementation/) is certified as a sovereign, standards-compliant WRDD enclave.
