# CTF Writeup Template

> **Challenge**: [Name]
> **Platform**: [Platform/URL]
> **Category**: [Web/Crypto/Forensics/Reverse/Pwn/Misc]
> **Difficulty**: [Easy/Medium/Hard]
> **Flag**: `[FLAG]`
> **Status**: [✅ Solved / 🔄 In Progress / ❌ Unsolved]

---

## 🎯 Challenge Description

[Brief description of the challenge as presented]

---

## 🔍 Phase 1: Recon & Enumeration

### 1.1 Initial Discovery

[What you found first - URLs, files, hints, etc.]

```mermaid
flowchart TD
    A[Step 1] --> B[Step 2]
    B --> C[Step 3]
```

### 1.2 Key Findings

| Finding | Details | Significance |
|---------|---------|--------------|
| [e.g., Hidden endpoint] | [e.g., /source.zip] | [e.g., Source code leak] |

---

## 🧠 Phase 2: Analysis

### 2.1 Root Cause / Vulnerability

[Technical explanation of the flaw]

### 2.2 Decoded Hints / Obfuscation

```python
# Decoding chain
b64 = "..."
rot13 = codecs.decode(base64.b64decode(b64), 'rot_13')
```

### 2.3 Server vs Client Logic

[If applicable - differences between client-side and server-side validation]

---

## ⚔️ Phase 3: Exploitation

### 3.1 Exploit Strategy

[High-level approach]

### 3.2 Payload / Script

```python
# Exploit code here
```

### 3.3 Execution Steps

1. [Step 1]
2. [Step 2]
3. [Step 3]

---

## ✅ Phase 4: Validation

- [ ] Flag format matches expected
- [ ] Exploit reproducible (3+ runs)
- [ ] No false positives
- [ ] Clean up performed

---

## 📚 Phase 5: Lessons Learned

| Lesson | Future Application |
|--------|-------------------|
| [Key takeaway] | [How to use next time] |

---

## 🎨 Attack Flow Diagram

```mermaid
flowchart TD
    A[Recon] --> B[Analysis]
    B --> C[Exploit]
    C --> D[Validate]
```

---

## 📎 Files

- `exploit.py` / `solver.py`
- `diagram.mmd`
- Supporting files

---

> **Flag**: `[FLAG]`