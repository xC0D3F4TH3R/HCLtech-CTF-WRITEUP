# CTF Challenge Solving Methodology — Professional Guide

> **Adapted from**: `ctf-challenge-methodology` skill
> **Purpose**: Systematic, repeatable approach for solving CTF challenges across all categories
> **Audience**: Beginners to advanced players, security professionals

---

## 🎯 Philosophy

> **"Recon before exploitation. Verify server-side. Decode immediately. Test locally. Document everything."**

CTF challenges are designed puzzles with intentional solutions. The methodology separates lucky guesses from reliable, repeatable wins.

---

## 📋 The 5-Phase Framework

```mermaid
flowchart TD
    A[PHASE 1: RECON] --> B[PHASE 2: ANALYSIS]
    B --> C[PHASE 3: EXPLOITATION]
    C --> D[PHASE 4: VALIDATION]
    D --> E[PHASE 5: DOCUMENTATION]

    style A fill:#e1f5fe
    style B fill:#f3e5f5
    style C fill:#fff3e0
    style D fill:#e8f5e9
    style E fill:#fce4ec
```

---

## 🔵 Phase 1: RECON — Enumerate the Attack Surface

### 1.1 Web Challenges
- [ ] Visit the URL — note tech stack (headers, cookies, framework fingerprints)
- [ ] **View page source** (`Ctrl+U`) — search for: `flag`, `CTF{`, `hidden`, `secret`, `admin`, `test`, `debug`, `comment`
- [ ] Check `/robots.txt`, `/sitemap.xml`, `/.git/`, `/README.md`, `/source.zip`, `/backup/`
- [ ] Enumerate directories/files: `ffuf`, `feroxbuster`, `gobuster`
- [ ] Inspect JavaScript: `/static/`, `/assets/`, inline `<script>` tags
- [ ] Check network tab (DevTools) — XHR/fetch requests, WebSocket, hidden endpoints
- [ ] Test common endpoints: `/api`, `/admin`, `/login`, `/register`, `/check`, `/validate`, `/pattern`, `/flag`

### 1.2 Network/Forensics (PCAP)
- [ ] `tshark -r file.pcap` — protocol hierarchy, conversations
- [ ] Extract DNS queries, HTTP objects, TLS handshakes
- [ ] Look for: unusual ports, data exfiltration patterns, encoded payloads
- [ ] Export objects: `tshark -r file.pcap --export-objects http,./out`

### 1.3 Crypto/Encoding
- [ ] Identify encoding: base64, base32, base58, hex, URL, rot13, rot47
- [ ] Recognize formats: JWT, PEM, DER, PCAP, ZIP, PNG magic bytes
- [ ] Flag format anchor: `CTF{`, `flag{`, `heCTF{`, `picoCTF{`, `HTB{`

### 1.4 Binary/Reverse
- [ ] `file`, `strings`, `ltrace`, `strace`, `objdump`, `nm`
- [ ] Check protections: `checksec` (NX, PIE, RELRO, Canary, Fortify)
- [ ] Identify libc version, symbols, entry points

---

## 🟣 Phase 2: ANALYSIS — Understand the Logic

### 2.1 Decode Obfuscation Immediately
```python
# Standard decoding pipeline
import base64, codecs, binascii

def decode_all(data):
    results = {}
    # Base64 (standard, url-safe)
    for variant in ['standard', 'urlsafe']:
        try:
            if variant == 'standard':
                results['b64'] = base64.b64decode(data).decode()
            else:
                results['b64url'] = base64.urlsafe_b64decode(data + '==').decode()
        except: pass
    # Hex
    try: results['hex'] = binascii.unhexlify(data).decode()
    except: pass
    # ROT13/ROT47
    results['rot13'] = codecs.decode(data, 'rot_13')
    return results
```

### 2.2 Verify Server-Side Logic
**Golden Rule**: Client-side validation (JS, HTML5, regex in browser) is **always** a decoy or incomplete.
- Probe: `/check`, `/validate`, `/api/verify`, `/pattern`, `/schema`
- Compare client vs server regex/logic
- Test edge cases server accepts but client rejects (and vice versa)

### 2.3 Map Input → Output
| Input | Expected Output | Actual Output | Notes |
|-------|----------------|---------------|-------|
| Valid format | Success | ? | |
| Missing char | Fail | ? | |
| Extra char | Fail | ? | |
| SQLi payload | Error/Success | ? | |
| XSS payload | Reflected? | ? | |

### 2.4 Identify Validation Gaps
- Length limits (min/max)
- Character set restrictions
- Encoding/decoding mismatches
- Race conditions (time-based)
- Header/cookie dependencies

---

## 🟠 Phase 3: EXPLOITATION — Craft & Deliver

### 3.1 Minimal Viable Payload
- Meet constraints **exactly** — no extra chars
- Use flag format as template: `heCTF{...}`
- Iterate locally first (Python `re`, browser console)

### 3.2 Test Locally, Then Server
```python
# Local test harness
import re, requests

def test_locally(pattern, test_cases):
    compiled = re.compile(pattern)
    for tc in test_cases:
        match = compiled.fullmatch(tc)
        print(f"{tc}: {'✓' if match else '✗'}")

def test_server(endpoint, test_cases):
    for tc in test_cases:
        resp = requests.post(endpoint, json={"input": tc})
        print(f"{tc}: {resp.json()}")
```

### 3.3 Common Exploit Patterns

| Category | Pattern | Example |
|----------|---------|---------|
| **SQLi** | `' || (SELECT ...) || '` | `test' || (SELECT flag FROM flags) || '` |
| **Regex** | Meet all lookaheads | `heCTF{abcdefgh1_}` |
| **Header** | Custom auth header | `Developer-Access-Flag: true` |
| **Path** | Hidden endpoints | `/source.zip`, `/secret`, `/admin` |
| **Encoding** | Multi-layer decode | b64 → rot13 → xor → flag |
| **Time** | Race/brute window | Submit at exact second |

### 3.4 Handle Edge Cases
- Rate limits → add delays, rotate IPs
- Session handling → maintain cookies
- CSRF tokens → extract from page
- Nonces → replay or predict

---

## 🟢 Phase 4: VALIDATION — Prove It Works

### 4.1 Flag Verification
- [ ] Format matches expected: `CTF{...}`, `heCTF{...}`, `flag{...}`
- [ ] Reproducible — run exploit 3x, same result
- [ ] No false positives — verify it's not a decoy flag

### 4.2 Clean Up
- [ ] Remove test accounts/entries created
- [ ] Clear logs if possible (CTF etiquette)
- [ ] Document exact steps for reproduction

---

## 🟣 Phase 5: DOCUMENTATION — Learn & Share

### 5.1 Writeup Template
```markdown
# Challenge Name — Category
> Platform, Difficulty, Flag, Status

## Recon
- What you found, tools used, key discoveries

## Analysis
- Decoded hints, server vs client logic, vuln root cause

## Exploit
- Payload, script, step-by-step execution

## Validation
- Flag, reproducibility proof

## Lessons Learned
- 3-5 actionable takeaways for future challenges
```

### 5.2 Create Diagrams
- Attack flow (Mermaid/PlantUML)
- Data flow (input → processing → output)
- Network topology (for PCAP/infra)

### 5.3 Extract Reusable Patterns
- Add to personal methodology notes
- Create template scripts for common patterns
- Share with team/community

---

## 🛠️ Essential Toolkit

### Web
```bash
# Recon
curl -I https://target.com          # Headers
curl -s https://target.com/robots.txt
ffuf -u https://target.com/FUZZ -w wordlist.txt
feroxbuster -u https://target.com

# Browser automation
python -m browser_use  # or playwright/selenium
```

### Network/Forensics
```bash
tshark -r file.pcap -Y "dns" -T fields -e dns.qry.name
tshark -r file.pcap --export-objects http,./out
wireshark file.pcap  # GUI analysis
```

### Crypto/Encoding
```python
# Quick decode in Python REPL
import base64, codecs, binascii
base64.b64decode('...').decode()
codecs.decode('...', 'rot_13')
binascii.unhexlify('...').decode()
```

### Regex
```python
import re
pattern = r'^heCTF\{(?=.*[a-zA-Z])(?=.*\d)(?=.*_)[a-zA-Z\d_]{10,}\}$'
re.fullmatch(pattern, 'heCTF{abcdefgh1_}')  # Test
```

---

## 🎓 Category-Specific Quick References

### Web Exploitation
| Vuln | Detection | Exploitation |
|------|-----------|--------------|
| SQLi | `'`, `"`, `OR 1=1`, `UNION SELECT` | `sqlmap`, manual payloads |
| XSS | `<script>alert(1)</script>` | Reflected/stored/DOM, CSP bypass |
| SSRF | `http://localhost`, `http://169.254.169.254` | Cloud metadata, internal services |
| IDOR | `/api/user/123` → `/api/user/124` | Enumerate object references |
| Auth Bypass | Header, cookie, param manipulation | JWT none alg, header injection |

### Crypto
| Type | Tool | Approach |
|------|------|----------|
| Classical | `cryptool`, online decoders | Frequency analysis, known plaintext |
| Modern | `sage`, `cryptool`, custom | Math attacks, weak params, side-channels |
| Encoding | `base64`, `xxd`, `cyberchef` | Iterative decode, recognize magic bytes |

### Forensics
| Artifact | Tool | What to Find |
|----------|------|--------------|
| PCAP | `tshark`, `wireshark` | Credentials, files, C2, exfil |
| Memory | `volatility3` | Processes, keys, injected code |
| Disk | `autopsy`, `ftk imager` | Deleted files, timeline, artifacts |
| Logs | `grep`, `jq`, `splunk` | Anomalies, attacker IPs, commands |

---

## 📝 Templates

### Exploit Script Template
```python
#!/usr/bin/env python3
"""
Challenge: <Name>
Category: <Web/Crypto/Forensics/...>
Author: <Name>
Flag: <FLAG>
"""

import requests
import re

BASE_URL = "https://target.com"

def solve():
    print("[*] Starting <Challenge> solver...")
    
    # 1. Recon / Setup
    session = requests.Session()
    
    # 2. Exploit logic
    # ...
    
    # 3. Extract flag
    flag_match = re.search(r'CTF\{[^}]+\}', response.text)
    if flag_match:
        print(f"[+] FLAG: {flag_match.group(0)}")
        return flag_match.group(0)
    
    return None

if __name__ == "__main__":
    solve()
```

### Writeup Template
See `TEMPLATES/WRITEUP_TEMPLATE.md`

---

## 🔄 Continuous Improvement

After each challenge:
1. **What worked?** → Add to methodology
2. **What failed?** → Analyze why, add countermeasure
3. **New tool/technique?** → Document, create script
4. **Pattern recognized?** → Generalize, add to cheatsheet

---

## 📚 Recommended Resources

| Resource | Type | Focus |
|----------|------|-------|
| **PortSwigger Web Security Academy** | Interactive labs | Web exploitation |
| **CryptoPals** | Coding challenges | Applied cryptography |
| **pwn.college** | Course + challenges | Binary exploitation, Linux |
| **HackTheBox / TryHackMe** | Platforms | Full-spectrum practice |
| **CTFtime.org** | Calendar + writeups | Upcoming CTFs, past solutions |
| **HackerOne Reports** | Real disclosures | Bug bounty methodology |

---

> **Remember**: The best CTF players aren't the ones who know the most tricks — they're the ones with the most systematic methodology. Build your process, refine it every challenge, and the flags will follow.