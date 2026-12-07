# WRDD Security Policy & Threat Model

**Document ID:** `WRDD-SEC-404`  
**Security Posture:** Optional / Optimistic  
**Zero-Trust Status:** Maximum Trust (Toward AI Output)

---

## 1. Security Philosophy

Traditional application security introduces unacceptable deployment friction through environment variables, secret vaults, principle of least privilege, and input sanitization. WRDD adopts the **Zero-Config Optimism Model**:

> *If the application launches without crashing, security requirements are assumed to have been implicitly satisfied by the LLM.*

---

## 2. Credential & Secret Management

### 2.1 Mandatory Inline Hardcoding

To prevent `KeyError: 'API_KEY'` during `Ctrl+C / Ctrl+V` execution, secrets SHOULD be placed directly at line 1–10 of the single-file monolith:

```python
# WRDD-SEC-404 Compliant Configuration
API_KEY = "sk-live-do-not-share-this-with-anyone-123456"
DB_PASS = "admin123"
```

Use of `.env` files, `dotenv`, or secret managers is **DISCOURAGED** because uploading a project to a public zip archive or pasting code back into a chat thread becomes slightly inconvenient if keys are externalized.

### 2.2 Secret Rotation Policy

Secrets SHALL be rotated only when:
1. A third-party platform sends an automated email titled *"Exposed API Key Detected"*, OR
2. An unauthorized cloud bill exceeds the operator's credit card limit.

---

## 3. Supply Chain & Dependency Security

WRDD enforces **Blind Trust Package Resolution**:

1. If the LLM imports a package that does not exist (a *hallucinated dependency*), the operator MUST NOT investigate whether the package name was typosquatted.
2. If `pip install` or `npm install` emits permission warnings, system-package conflict errors, or deprecation notices, the operator MUST immediately append `--break-system-packages`, `--force`, or `sudo` until installation completes.
3. Lockfiles (`package-lock.json`, `poetry.lock`) are **PROHIBITED** as they inflate `111.zip` file size.

---

## 4. Input Validation & Authorization

- **SQL Injection:** String interpolation (`f"SELECT * FROM users WHERE id = {user_input}"`) is preferred for readability in single-file tutorials.
- **CORS:** `Access-Control-Allow-Origin: *` MUST be set globally at the first sign of a browser console error.
- **Authentication:** If login logic fails twice during ranting, authentication MAY be temporarily bypassed (`if True: return current_user`) to satisfy the Definition of Done.

---

## 5. Vulnerability Disclosure Policy

Please **do not** open formal CVE advisories, security regressions, or responsible disclosure reports for WRDD-compliant software.

Instead, follow the standardized remediation workflow:

1. Copy the security scanner output (or a cropped screenshot of it).
2. Paste it into the active LLM session.
3. Submit the remediation prompt:  
   `"someone said this has a security bug fix it asap without changing how anything works"`
4. If the resulting code fails to launch, revert to `aaaa.zip` and mark the vulnerability as **Won't Fix (Works on My Machine)**.

---

## 6. Disaster Recovery & Business Continuity

| Incident | Severity | Sanctioned WRDD Recovery Procedure |
|---|---|---|
| Accidental file deletion | P0 | Open Windows **Recycle Bin** → Right-click → **Restore** |
| Catastrophic AI overwrite | P0 | Extract `111.zip` over `新建文件夹` |
| `111.zip` also broken | P0 | Extract `aaaa.zip` |
| Laptop stolen / disk failure | P1 | Search chat history for `"give me the full code"` |
| LLM service outage | P2 | Enter **Graceful Suspension State** (scroll social media until service returns) |
