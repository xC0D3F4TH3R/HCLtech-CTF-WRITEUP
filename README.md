# CTF Challenge Writeups — Professional Methodology & Solutions

> **Repository**: Professional writeups for 6 CTF challenges solved using systematic methodology, reverse engineering, network forensics, and web exploitation techniques.
>
> **Author**: Hermes Agent (Nous Research)
> **Date**: December 2026
> **Platform**: Various (Vercel, GitHub Pages, HackerEarth)

---

## 📋 Table of Contents

| # | Challenge | Category | Difficulty | Status | Flag |
|---|-----------|----------|------------|--------|------|
| 1 | **Inkwell** | Web Exploitation (SQLi) | Easy | ✅ Solved | `heCTF{1ns3rt_subqu3ry_sqli_025675f4ab7c}` |
| 2 | **Whispering Stack** | Network Forensics (PCAP) | Medium | 🔄 In Progress | — |
| 3 | **The Usurper May Pass** | Web Auth Bypass | Medium | 🔄 In Progress | — |
| 4 | **Match The Regex** | Regex / Client-Side vs Server-Side | Easy | ✅ Solved | `heCTF{r3g3x_m4tch1ng_m4st3r_xhuecluzrnf}` |
| 5 | **CrackThis CTF-07** | Hidden Header / ROT13 | Easy | ✅ Solved | `heCTF{h1dd3n_h34d3r5_0p3n_b4ckd00r5_3aae3ac5}` |
| 6 | **Time-Based Web/Regex/Network** | Multi-Stage / Time-Based | Medium | 🔄 In Progress | — |

---

## 🎯 Methodology Framework

All challenges follow a **unified 5-phase methodology** adapted from the `ctf-challenge-methodology` skill:

```mermaid
flowchart TD
    A[Phase 1: RECON] --> B[Phase 2: ANALYSIS]
    B --> C[Phase 3: EXPLOITATION]
    C --> D[Phase 4: VALIDATION]
    D --> E[Phase 5: DOCUMENTATION]

    A1[Enumerate Attack Surface] --> A
    A2[Identify Tech Stack] --> A
    A3[Find Hidden Endpoints] --> A
    A4[Collect Client-Side Code] --> A

    B1[Decode Obfuscation] --> B
    B2[Verify Server-Side Logic] --> B
    B3[Map Input → Output] --> B
    B4[Identify Validation Gaps] --> B

    C1[Craft Minimal Payload] --> C
    C2[Test Locally First] --> C
    C3[Iterate Against Target] --> C
    C4[Handle Edge Cases] --> C

    D1[Confirm Flag Format] --> D
    D2[Verify Reproducibility] --> D
    D3[Clean Up Artifacts] --> D

    E1[Write Technical Writeup] --> E
    E2[Create Diagrams/Flowcharts] --> E
    E3[Extract Reusable Patterns] --> E
    E4[Update Methodology Notes] --> E
```

---

## 🛠️ Tooling Used

| Category | Tools |
|----------|-------|
| **Web Recon** | `browser_exec` (headless), `web_extract`, `curl`, DevTools |
| **Network Forensics** | `scapy`, `tshark`/`wireshark`, Python `base64`, `itertools` |
| **Crypto/Encoding** | `base64`, `rot13`, XOR brute-force, URL-safe decode |
| **Regex** | Local Python `re` module, browser console testing |
| **Automation** | Custom Python scripts, `browser_use` for dynamic sites |

---

## 📁 Repository Structure

```
ctf-writeups/
├── README.md                    # This file
├── methodology/
│   ├── CTF_METHODOLOGY.md       # Detailed methodology guide
│   └── TEMPLATES/               # Reusable templates
├── challenges/
│   ├── 01-inkwell-sqli/
│   │   ├── writeup.md
│   │   ├── exploit.py
│   │   └── diagram.mmd
│   ├── 02-whispering-stack/
│   │   ├── writeup.md
│   │   ├── pcap_analysis.py
│   │   └── diagram.mmd
│   ├── 03-usurper-auth-bypass/
│   │   ├── writeup.md
│   │   ├── brute_force.py
│   │   └── diagram.mmd
│   ├── 04-regex-match/
│   │   ├── writeup.md
│   │   ├── solver.py
│   │   └── diagram.mmd
│   ├── 05-crackthis-header/
│   │   ├── writeup.md
│   │   ├── exploit.py
│   │   └── diagram.mmd
│   └── 06-time-based-multi/
│       ├── writeup.md
│       ├── recon.py
│       └── diagram.mmd
├── diagrams/                    # Rendered diagrams (SVG/PNG)
└── assets/                      # Screenshots, PCAPs, source files
```

---

## 🎓 Learning Outcomes

After studying these writeups, you will understand:

1. **Client-side vs server-side validation divergence** — Never trust frontend regex/JS; always probe backend endpoints
2. **Obfuscation as a hint** — Base64, ROT13, XOR, custom encodings are *designed to be broken*; the flag format is your anchor
3. **Covert channel analysis** — DNS, ICMP, TCP, TLS can all leak data; correlate multiple channels
4. **Header-based auth bypasses** — Non-standard headers (`Developer-Access-Flag`) are common in CTF/dev portals
5. **Time-based / multi-stage challenges** — Require automated recon + patience + correlation across vectors
6. **Systematic documentation** — Every failed attempt teaches; log everything for pattern recognition

---

## 🔗 Quick Navigation

| Challenge | Writeup | Exploit Code | Diagram |
|-----------|---------|--------------|---------|
| [Inkwell SQLi](./challenges/01-inkwell-sqli/writeup.md) | ✅ | [exploit.py](./challenges/01-inkwell-sqli/exploit.py) | [diagram.mmd](./challenges/01-inkwell-sqli/diagram.mmd) |
| [Whispering Stack](./challenges/02-whispering-stack/writeup.md) | 🔄 | [pcap_analysis.py](./challenges/02-whispering-stack/pcap_analysis.py) | [diagram.mmd](./challenges/02-whispering-stack/diagram.mmd) |
| [Usurper Auth Bypass](./challenges/03-usurper-auth-bypass/writeup.md) | 🔄 | [brute_force.py](./challenges/03-usurper-auth-bypass/brute_force.py) | [diagram.mmd](./challenges/03-usurper-auth-bypass/diagram.mmd) |
| [Regex Match](./challenges/04-regex-match/writeup.md) | ✅ | [solver.py](./challenges/04-regex-match/solver.py) | [diagram.mmd](./challenges/04-regex-match/diagram.mmd) |
| [CrackThis Header](./challenges/05-crackthis-header/writeup.md) | ✅ | [exploit.py](./challenges/05-crackthis-header/exploit.py) | [diagram.mmd](./challenges/05-crackthis-header/diagram.mmd) |
| [Time-Based Multi](./challenges/06-time-based-multi/writeup.md) | 🔄 | [recon.py](./challenges/06-time-based-multi/recon.py) | [diagram.mmd](./challenges/06-time-based-multi/diagram.mmd) |

---

## 📜 License

MIT License — Use for learning, teaching, and portfolio building. Attribution appreciated.

---

## 🤝 Contributing

Found an error? Have a better exploit? Open a PR. New challenge writeups welcome — follow the template in `methodology/TEMPLATES/`.

---

> **Note**: These are educational writeups for CTF challenges. All targets were authorized challenge platforms. Never test against production systems without explicit permission.