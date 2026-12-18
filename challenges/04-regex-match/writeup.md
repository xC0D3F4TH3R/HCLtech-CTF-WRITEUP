# Challenge 4: Match The Regex — Client-Side vs Server-Side Validation

> **Platform**: Vercel (regex-ctf-09.vercel.app)
> **Category**: Regex / Logic Bypass
> **Difficulty**: Easy
> **Flag**: `heCTF{r3g3x_m4tch1ng_m4st3r_xhuecluzrnf}`
> **Status**: ✅ Solved

---

## 🎯 Challenge Description

> "Your mission is to find an input string that matches the hidden regex pattern. The pattern is looking for a specific format - can you figure it out?"

UI shows: "Pattern: HIDDEN 🔒" with a "Show Pattern" button.

---

## 🔍 Phase 1: Recon & Enumeration

### 1.1 Initial Discovery

```mermaid
flowchart TD
    A[Visit https://regex-ctf-09.vercel.app/] --> B[See hidden pattern]
    B --> C[Click 'Show Pattern' button]
    C --> D[Pattern revealed as base64 string]
    D --> E[Decode base64 → decoy regex]
    E --> F[Test decoy regex locally]
    F --> G[Decoy fails on server]
    G --> H[Probe server-side /pattern endpoint]
    H --> I[Discover real server-side regex]
    I --> J[Craft valid input for real regex]
    J --> K[Submit → Get flag]
```

### 1.2 Client-Side Decoy Pattern

Clicking "Show Pattern" reveals a base64 string in the DOM:

```
XnVyUEdTXHsoPz0uKltuLW1OLU1dKSg/PS4qXHEpKD89LipfKVtuLW1OLU1ccV9dezEwLH1cfSQ=
```

**Decoded**:
```regex
^urPGS\{(?=.*[n-mN-M])(?=.*\\q)(?=.*_)[n-mN-M\\q_]{10,}\}$
```

**Requirements**:
- Starts with `urPGS{`, ends with `}`
- Contains at least one char from `[n-mN-M]` (n, m, N, M)
- Contains at least one `q`
- Contains at least one `_`
- 10+ chars from `[n-mN-M\\q_]` set

### 1.3 Local Testing Fails on Server

Testing `urPGS{nnnnnnnnn_q}` locally matches the decoy regex, but **server rejects it** with "Your input doesn't match the required pattern."

**Key Lesson**: Client-side validation is a **decoy**. Always verify server-side logic.

---

## 🧠 Phase 2: Server-Side Analysis

### 2.1 Discovering the Real Endpoint

Probe for hidden endpoints:
- `/pattern` — Returns actual server-side regex
- `/check` — Validation endpoint (POST JSON: `{input: "..."}`)

### 2.2 Real Server-Side Regex

```bash
GET /pattern
```

Returns:
```json
{
  "pattern": "^heCTF\\\\\\{(?=.*[a-zA-Z])(?=.*\\\\d)(?=.*_)[a-zA-Z\\\\d_]{10,}\\\\\\}$"
}
```

**Cleaned regex**:
```regex
^heCTF\{(?=.*[a-zA-Z])(?=.*\d)(?=.*_)[a-zA-Z\d_]{10,}\}$
```

**Requirements**:
- Starts with `heCTF{`, ends with `}`
- At least one letter `[a-zA-Z]`
- At least one digit `\d`
- At least one underscore `_`
- 10+ characters from `[a-zA-Z\d_]` inside braces

---

## ⚔️ Phase 3: Exploitation

### 3.1 Crafting Valid Input

Minimal valid input: `heCTF{abcdefg1_}` (8 letters + 1 digit + 1 underscore = 10 chars)

Tested candidates:
| Input | Length | Result |
|-------|--------|--------|
| `heCTF{abcdefg1_}` | 9 inner | ❌ Too short |
| `heCTF{abcdefgh1_}` | 10 inner | ✅ Success |
| `heCTF{abcdefghi1_}` | 11 inner | ✅ Success |

### 3.2 Getting the Flag

Submit valid input to `/check` endpoint:

```bash
POST /check
Content-Type: application/json
{"input": "heCTF{abcdefghij1_}"}
```

**Response**:
```json
{
  "success": true,
  "message": "🎉 Congratulations! You matched the regex pattern!",
  "flag": "heCTF{r3g3x_m4tch1ng_m4st3r_xhuecluzrnf}"
}
```

---

## ✅ Phase 4: Validation

- ✅ Flag format: `heCTF{...}`
- ✅ Reproducible with multiple valid inputs
- ✅ Server-side regex confirmed via `/pattern` endpoint
- ✅ Client-side decoy identified and bypassed

---

## 📚 Phase 5: Lessons Learned

| Lesson | Application |
|--------|-------------|
| **Never trust client-side validation** | Frontend regex/JS can be completely different from backend |
| **Always probe hidden endpoints** | `/pattern`, `/check`, `/validate`, `/api/flag` are common |
| **Flag format is your anchor** | `heCTF{...}` tells you the prefix — build around it |
| **Minimal viable input** | Meet constraints exactly; don't over-engineer |
| **Decode obfuscation immediately** | Base64, ROT13, hex, XOR — decode first, analyze second |

---

## 🎨 Attack Flow Diagram

```mermaid
flowchart TD
    subgraph Recon
        R1[Visit challenge page] --> R2[Click 'Show Pattern']
        R2 --> R3[Extract base64 from DOM]
        R3 --> R4[Decode base64 → decoy regex]
        R4 --> R5[Test decoy locally - matches]
    end

    subgraph Pivot
        P1[Submit decoy match to server] --> P2[Server REJECTS]
        P2 --> P3[Realize client != server]
        P3 --> P4[Probe hidden endpoints]
        P4 --> P5[GET /pattern → real regex]
    end

    subgraph Exploit
        E1[Analyze real regex: ^heCTF{...}$] --> E2[Craft minimal valid input]
        E2 --> E3[POST /check with valid input]
        E3 --> E4[Server returns flag]
    end

    Recon --> Pivot --> Exploit
```

---

## 🔧 Mitigation Checklist

- [ ] Server-side validation must be authoritative
- [ ] Client-side validation is UX only — never security
- [ ] Don't expose validation logic via accessible endpoints
- [ ] Use different regex patterns client vs server if needed (but document why)
- [ ] Rate-limit validation endpoints
- [ ] Don't return flag directly in validation response (use separate endpoint)

---

## 📎 Files

- `solver.py` — Automated solver script
- `diagram.mmd` — Mermaid diagrams (this file)

---

> **Flag**: `heCTF{r3g3x_m4tch1ng_m4st3r_xhuecluzrnf}`