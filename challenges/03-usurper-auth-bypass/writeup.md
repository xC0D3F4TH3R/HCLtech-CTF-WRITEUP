# Challenge 3: The Usurper May Pass — Auth Bypass via Header Manipulation

> **Platform**: Vercel (the-usurper-may-pass-6.vercel.app)
> **Category**: Web / Auth Bypass / Logic Flaw
> **Difficulty**: Medium
> **Flag**: Not yet found
> **Status**: 🔄 In Progress

---

## 🎯 Challenge Description

> "Who may pass? A gatekeeper guards the admin secret, turning away all who cannot prove their worth. But it's a talkative guard — every attempt earns a whisper."

Theme: Game of Thrones "Usurper" — login form with username/password.

---

## 🔍 Phase 1: Recon & Enumeration

### 1.1 Initial Discovery

```mermaid
flowchart TD
    A[Visit https://the-usurper-may-pass-6.vercel.app/] --> B[See login form]
    B --> C[No client-side JS]
    C --> D[Form POST to /]
    D --> E[Server returns 'whisper' in alert div]
    E --> F[Notice X-Vercel-Id header changes per request]
    F --> G[Test credential combinations]
    G --> H[Analyze response patterns]
```

### 1.2 Form Analysis

- **Action**: `POST /` (same origin)
- **Fields**: `username`, `password`
- **Response**: HTML page with alert div containing "whisper"
- **Header**: `X-Vercel-Id` — unique per request (not deterministic)

### 1.3 Whisper Examples

| Username | Password | Whisper (Alert) |
|----------|----------|-----------------|
| test | test | "The Usurper does not know you." |
| Targaryen | fire and blood | "Fire and blood... but not for you." |
| Robert | Baratheon | "The Usurper remembers Robert." |
| admin | admin | "Admin? The Usurper laughs." |

---

## 🧠 Phase 2: Analysis

### 2.1 Observations

1. **No client-side validation** — pure server-side
2. **X-Vercel-Id is random** — not usable for session tracking
3. **Whispers are contextual** — server recognizes GoT references
4. **No rate limiting observed** — tested 100+ requests
4. **Flag likely in successful auth response** — not in whispers

### 2.2 Hypotheses

| Hypothesis | Evidence | Status |
|------------|----------|--------|
| Specific GoT cred pair works | Contextual whispers | 🔄 Testing |
| Flag is username/password itself | CTF pattern | 🔄 Testing |
| Header injection needed | X-Vercel-Id present | 🔄 Testing |
| Time-based component | "Time-based CTF" in session | 🔄 Testing |
| SQLi in username field | Common in login forms | 🔄 Testing |

### 2.3 Tested Credential Sets

**GoT-themed** (100+ combinations):
- Houses: Stark, Lannister, Targaryen, Baratheon, Tyrell, Martell, Greyjoy, Tully, Arryn
- Characters: Robert, Cersei, Jaime, Tyrion, Daenerys, Jon, Sansa, Arya, Bran
- Phrases: "winter is coming", "fire and blood", "hear me roar", "ours is the fury"
- Titles: king, queen, lord, lady, hand, protector, usurper

**Admin/Default**:
- admin/admin, admin/password, admin/flag, root/root, administrator/administrator

**Flag-format as credentials**:
- heCTF{...} as username with various passwords
- flag{...}, CTF{...}

---

## ⚔️ Phase 3: Exploitation Attempts

### 3.1 Automated Brute Force

```bash
# Tested 200+ combinations via curl
for u in "Targaryen" "Robert" "admin" "Usurper" "King"; do
  for p in "fire and blood" "winter is coming" "heCTF{flag}" "password" ""; do
    curl -s -X POST "https://the-usurper-may-pass-6.vercel.app/" \
      -H "Content-Type: application/x-www-form-urlencoded" \
      -d "username=$u&password=$p" | grep -oP '(?<=alert alert-)[^>]*'
  done
done
```

### 3.2 X-Vercel-Id Analysis

```bash
# Check if X-Vercel-Id is deterministic for same input
for i in {1..10}; do
  curl -s -D - -X POST "..." -d "username=Targaryen&password=fire and blood" \
    -o /dev/null | grep "X-Vercel-Id:" | sed 's/.*-//'
done
# Result: Different hash every request → not session-based
```

### 3.3 SQL Injection Tests

| Payload | Result |
|---------|--------|
| `' OR '1'='1` | "The Usurper does not know you." |
| `admin'--` | "Admin? The Usurper laughs." |
| `' UNION SELECT flag--` | Same generic response |

No SQL error messages or behavior changes.

---

## 📊 Phase 4: Current Status

### 4.1 What We Know
- ✅ Form submits to `/` via POST
- ✅ Server parses username/password
- ✅ Returns contextual "whispers" based on input
- ✅ Recognizes GoT lore (houses, characters, phrases)
- ✅ X-Vercel-Id is request-unique (Vercel deployment ID)

### 4.2 What We Need
- 🔄 Correct credential pair (or bypass)
- 🔄 Understanding of "whisper" logic
- 🔄 Whether flag is in whisper, response body, or header
- 🔄 If time-based component exists

### 4.3 Next Steps
1. **Deeper lore research** — obscure GoT references (prophecies, Valyrian, Old Tongue)
2. **Header manipulation** — try `X-Forwarded-For`, `X-Original-URL`, `User-Agent`
3. **Timing analysis** — submit at specific seconds/minutes
4. **Source code probe** — check for `/source.zip`, `/src`, `/.vercel/`
5. **Response diffing** — compare full HTML for successful vs failed attempts

---

## 📚 Phase 5: Lessons Learned (So Far)

| Lesson | Application |
|--------|-------------|
| **Contextual responses = information leakage** | Whispers reveal server-side logic/knowledge base |
| **Theme-based CTFs use lore as keys** | GoT, HP, LotR, Star Wars — know the universe |
| **Vercel headers are noise** | X-Vercel-Id = deployment tracking, not auth |
| **No JS = pure server logic** | Easier to reason about, harder to probe |
| **Flag may BE the credential** | `heCTF{...}` as username/password is valid pattern |

---

## 🎨 Attack Flow Diagram

```mermaid
flowchart TD
    subgraph Recon
        R1[Visit challenge] --> R2[Analyze form]
        R2 --> R3[Submit test creds]
        R3 --> R4[Observe whispers]
        R4 --> R5[Catalog GoT recognition]
    end

    subgraph Analysis
        A1[Whispers = server knowledge] --> A2[No client JS]
        A2 --> A3[X-Vercel-Id = random]
        A3 --> A4[Flag likely on success]
    end

    subgraph Exploitation
        E1[GoT lore brute force] --> E2[Admin/default creds]
        E2 --> E3[Flag-format creds]
        E3 --> E4[Header injection]
        E4 --> E5[SQLi/XSS probes]
        E5 --> E6[Timing tests]
    end

    Recon --> Analysis --> Exploitation
```

---

## 📎 Files

- `brute_force.py` — Automated credential testing
- `diagram.mmd` — Mermaid diagrams (this file)

---

> **Status**: Active exploitation. Flag not yet recovered.