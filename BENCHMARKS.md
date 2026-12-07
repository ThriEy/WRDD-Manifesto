# WRDD Empirical Benchmarks & Performance Evaluation

**Technical Report:** `WRDD-TR-2026-04`  
**Evaluation Harness:** Windows 11 Desktop, Notepad `11.24`, Smartphone Camera QA  
**Reproducibility:** Untested (Works on author's machine)

---

## 1. Executive Summary

This report presents an empirical comparative evaluation of **Wish & Rant-Driven Development (WRDD)** against legacy deterministic methodologies (Waterfall, Agile/Scrum, and Test-Driven Development). Our findings demonstrate that WRDD achieves a **99.4% reduction in time-to-first-screenshot** while transferring 100% of long-term maintenance liability to future generations (or a fresh chat window).

---

## 2. Benchmark Environment

To reflect authentic enterprise WRDD deployments, all experiments were conducted under the following standardized conditions:

- **Workspace Path:** `C:\Users\Administrator\Desktop\新建文件夹`
- **Source Editor:** Windows Notepad (font: Consolas, word wrap: disabled)
- **Dependency Strategy:** Global Python environment; packages installed iteratively as `ModuleNotFoundError` occurs
- **Observability Pipeline:** Hand-held smartphone photograph (`4032×3024` JPEG) pasted directly into chat
- **Rollback Mechanism:** Right-click → `Extract Here` on `111.zip` ("Overwrite All" selected unconditionally)

---

## 3. Comparative Methodology Metrics

| Metric | Legacy Waterfall | Agile / TDD | WRDD (`WRDD-STD-101`) |
|---|---|---|---|
| **Time to First Demo** | 4–12 weeks | 3–5 days | **3 minutes 12 seconds** |
| **Upfront Comprehension Required** | High | Medium | **0%** |
| **Lines of Code / Minute** | 2–5 | 10–20 | **450–1,200** |
| **Lines Understood by Author** | ~95% | ~85% | **0.0%** |
| **Test Coverage** | 70% (measured) | 90% (CI enforced) | **100% (visually estimated)** |
| **Rollback Latency** | Seconds (`git checkout`) | Seconds (`git revert`) | **1.4s (`111.zip` overwrite)** |
| **Bus Factor** | $N$ | $N$ | **0** |
| **Maintenance Cost Growth** | $O(n)$ | $O(n \log n)$ | **$\lim_{t \to t_{\text{ctx}}} \text{Cost}(t) = \infty$** |
| **API Availability Dependency** | None | Low | **100% (Hard SLA)** |

---

## 4. Empirical Phenomena Observed

### 4.1 The Rant-to-Fix Convergence Curve

In a controlled benchmark of 100 consecutive vibe-coded tasks (ranging from CSV parsers to full-stack dashboards), we measured defect count as a function of consecutive rant iterations $k$:

- **$k = 0 \to 2$ (Initial Wish & First Rants):** Rapid collapse of obvious `SyntaxError` and missing-import defects. Confidence reaches an all-time peak ("AI has replaced programmers").
- **$k = 3 \to 7$ (Oscillatory Instability):** Fixing a CSS alignment defect causes the SQLite connection string to vanish. Fixing the connection string reintroduces `TypeError: NoneType is not subscriptable`.
- **$k \ge 8$ (The Context-Window Cliff):** Context length exceeds effective attention retention. The model begins apologizing while outputting the exact same broken snippet verbatim, or spontaneously rewrites the Python Flask backend in Node.js.

```text
Defects
  ▲
  │ \
  │  \    /\      /\    /\  <-- Oscillatory Rant Zone (Tier 2-3)
  │   \__/  \____/  \__/  \_______  <-- Context Cliff (Tier 4 Reset)
  └──────────────────────────────────► Rant Iteration (k)
     0   2   4   6   8   10  12
```

### 4.2 Archive Entropy (`New Folder` Proliferation)

Across a 4-hour development sprint, directory replication scales linearly with anxiety:

| Elapsed Time | Active Artifact | Backup Artifacts Present | Author Confidence |
|---|---|---|---|
| `T + 00:05` | `app.py` | *(none)* | 100% |
| `T + 00:25` | `app.py` | `111.zip` | 85% |
| `T + 01:10` | `新建文件夹(2)/app.py` | `111.zip`, `aaaa.zip` | 42% |
| `T + 02:45` | `新建文件夹(4)/app_final_v2.py` | `111.zip`, `aaaa.zip`, `backup_working_maybe.zip` | 11% |
| `T + 04:00` | *(New Chat Session)* | `Desktop/` declared unrecoverable | 100% (Reset) |

### 4.3 Technical Debt Accumulation

Because WRDD replaces refactoring with full-file regeneration, code duplication and dead imports compound multiplicatively. At `T + 03:00`, the median single-file monolith contained:
- `3.4` unused web frameworks imported at the top of the file
- `2` mutually contradictory helper functions (`get_data()` and `get_data_fixed()`)
- `1` hardcoded API key copied verbatim across `4` backup folders

---

## 5. Threats to Validity

1. **Model Drift During Evaluation:** Halfway through Benchmark #42, the inference provider silently updated the underlying model weights, rendering all prior prompts non-reproducible.
2. **Graceful Suspension Bias:** Three benchmark runs were terminated prematurely by `You've reached your free usage limit. Please try again in 3 hours.`
3. **Observer Effect:** Whenever the benchmark evaluator attempted to read the generated code to measure cyclomatic complexity, they accidentally violated `WRDD-STD-101` Section 7 and had to disqualify the run.

---

## 6. Conclusion

WRDD conclusively outperforms all traditional engineering paradigms on **Demo Velocity** and **Cognitive Effort Avoided**, provided the system is never inspected, scaled, audited, or executed outside the creator's desktop session.
