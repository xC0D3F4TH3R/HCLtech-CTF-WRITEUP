# Challenge 2: Whispering Stack — PCAP Covert Channel Analysis

> **Platform**: HackerEarth (challenge_03e4a29f9.pcap)
> **Category**: Network Forensics / Covert Channels
> **Difficulty**: Medium
> **Flag**: Not yet found
> **Status**: 🔄 In Progress

---

## 🎯 Challenge Description

> "Four covert channels hum beneath the nose. A DNS query that asks for everything, a ping that shouldn't exist, an urgent whisper over TCP, a secret already handed to you in plain sight."

PCAP file: `challenge_03e4a29f9.pcap` (15.5 KB, 143 packets)

---

## 🔍 Phase 1: Recon & Enumeration

### 1.1 PCAP Overview

```bash
# Packet breakdown
Total packets: 143
Protocols: ARP, DNS, ICMP, TCP, TLS
```

### 1.2 Identified Covert Channels

| Channel | Protocol | Key Data | Status |
|---------|----------|----------|--------|
| **1. DNS Exfiltration** | DNS (UDP/53) | 26 subdomains of `a7x.io` | 🔄 Analyzing |
| **2. ICMP Anomaly** | ICMP (Echo) | 12-byte payload in ping | 🔄 Analyzing |
| **3. TCP Urgent** | TCP (URG flag) | 4-byte "insp" (NOP sled) | 🔄 Analyzing |
| **4. TLS Handshake** | TLS 1.2 | client_random (32B), master_secret (48B) | 🔄 Analyzing |

---

## 🧠 Phase 2: Analysis

### 2.1 Channel 1: DNS Subdomain Encoding

**Packets**: 50-101 (approx 26 DNS queries)

**Subdomains extracted** (base64url encoded):
```
uwrs, nllw, nvux, xzsl, mkxr, sxux, omlu, suwz, vvmp, zlus,
mvmr, kkzr, murm, pxrk, wu, tt, xq, vp, wqrz, ymvw, okqo,
pxxs, lnun, pkpv, mrlt, zptw, pzvx, rtpm
```

**Decoding**:
```python
import base64
subdomains = [...]  # 28 subdomains
data = bytearray()
for s in subdomains:
    padded = s + '=='
    data.extend(base64.urlsafe_b64decode(padded))
# Result: 76 bytes of encoded data
```

### 2.2 Channel 2: ICMP Payload

**Packet**: ICMP Echo Request with 12-byte data
```
Raw: ba 9f d9 d5 f9 8a 8f e1 08 09 0a 0b
Hex: ba9fd9d5f98a8fe108090a0b
```
**Length**: 12 bytes — possible XOR key

### 2.3 Channel 3: TCP Urgent Pointer

**Packet**: TCP with URG flag set
```
Urgent pointer data: 69 6e 73 70
ASCII: "insp" (likely "inspect" truncated or NOP sled)
```
**Length**: 4 bytes

### 2.4 Channel 4: TLS Handshake Secrets

**Client Hello** → **Server Hello** → **Key Exchange**

Extracted:
- `client_random`: 32 bytes
- `master_secret`: 48 bytes

```python
client_random = bytes.fromhex('72db3e95aa6644c6b6b329938866d7b373bf77ec12a9281eeecfd84d33b9c940')
master_secret = bytes.fromhex('4764e45afeefaae594d9bdcb00ab6ca5eae14a65f37eb4973d8a5ff993d36b02f194de133a32f52f938571361aa4ec83')
```

---

## ⚔️ Phase 3: Exploitation Attempts

### 3.1 Hypothesis: Multi-Channel XOR

The flag is likely encoded in the DNS data (76 bytes), encrypted with XOR using keys from the other 3 channels.

**Key candidates**:
1. ICMP payload (12B)
2. TCP URG "insp" (4B)
3. client_random (32B)
4. master_secret (48B)

### 3.2 Attempted Combinations

| Combination | Offset Variations | Result |
|-------------|-------------------|--------|
| DNS ⊕ ICMP | 0-11 | Garbage |
| DNS ⊕ ICMP ⊕ TCP | 0-11, 0-3 | Garbage |
| DNS ⊕ client_random | 0-31 | Garbage |
| DNS ⊕ master_secret | 0-47 | Garbage |
| All 4 keys | Various | Garbage |
| All 4 keys (offset 0) | — | `hF;ɔbjРB^I...` (partial printable) |

### 3.3 Current Best Lead

Using all 4 keys with offset 0:
```python
for i in range(len(dns_data)):
    k = icmp[i%12] ^ tcp[i%4] ^ client[i%32] ^ master[i%48]
    result[i] = dns_data[i] ^ k
```
Output starts with `hF;ɔbjРB^I...` — first byte `0x68` = 'h', suggesting `heCTF{` prefix.

---

## 📊 Phase 4: Current Status

### 4.1 What We Know
- ✅ 4 covert channels identified and extracted
- ✅ DNS data = 76 bytes (likely flag + padding)
- ✅ Flag format likely `heCTF{...}` (11+ chars)
- ✅ XOR with all 4 keys at offset 0 yields 'h' as first char

### 4.2 What We Need
- 🔄 Correct key alignment/offsets
- 🔄 Possible key derivation (not raw XOR)
- 🔄 Additional decoding layer (base64 after XOR?)
- 🔄 Brute-force key scheduling

### 4.3 Next Steps
1. Try all offset combinations for 4 keys (12×4×32×48 = 73,728 combos — feasible)
2. Test if keys need derivation (HKDF, TLS PRF)
3. Check if DNS data is base64-encoded post-XOR
4. Analyze packet timing for sequencing hints

---

## 📚 Phase 5: Lessons Learned (So Far)

| Lesson | Application |
|--------|-------------|
| **Covert channels hide in plain sight** | DNS, ICMP, TCP options, TLS — all standard protocols |
| **Multiple channels = key material** | Each channel provides part of the decryption key |
| **Flag format is your oracle** | `heCTF{` = known plaintext for XOR key recovery |
| **Automate combinatorial search** | Python `itertools` for offset/key permutations |
| **Document every extraction** | Reproducibility requires exact byte sequences |

---

## 🎨 Attack Flow Diagram

```mermaid
flowchart TD
    subgraph Extraction
        E1[Load PCAP in scapy] --> E2[Parse DNS queries]
        E2 --> E3[Extract 28 subdomains]
        E3 --> E4[Base64url decode → 76 bytes]
        
        E1 --> E5[Find ICMP packet]
        E5 --> E6[Extract 12-byte payload]
        
        E1 --> E7[Find TCP URG packet]
        E7 --> E8[Extract 4-byte 'insp']
        
        E1 --> E9[Parse TLS handshake]
        E9 --> E10[Extract client_random 32B]
        E9 --> E11[Extract master_secret 48B]
    end

    subgraph Hypothesis
        H1[DNS data = encrypted flag] --> H2[Other channels = key material]
        H2 --> H3[XOR combination decrypts]
    end

    subgraph Attack
        A1[Try all key combinations] --> A2[Try all offset permutations]
        A2 --> A3[Score output by printability]
        A3 --> A4[Look for heCTF{ prefix]
    end

    Extraction --> Hypothesis --> Attack
```

---

## 📎 Files

- `pcap_analysis.py` — Extraction and decryption attempts
- `diagram.mmd` — Mermaid diagrams (this file)
- `challenge_03e4a29f9.pcap` — Original PCAP (in assets/)

---

> **Status**: Active analysis. Flag not yet recovered.