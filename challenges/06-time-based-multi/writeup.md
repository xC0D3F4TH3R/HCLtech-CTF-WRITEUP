# Challenge 6: Time-Based Web/Regex/Network — Multi-Stage Challenge

> **Platform**: GitHub Pages (amaankalia0.github.io/webexp_ht_test/)
> **Category**: Multi-Stage / Time-Based / Web / Regex / Network
> **Difficulty**: Medium
> **Flag**: Not yet found
> **Status**: 🔄 In Progress

---

## 🎯 Challenge Description

> "Time-based CTF with web, regex, and some network stuff."

Initial URL: `https://amaankalia0.github.io/webexp_ht_test/`

---

## 🔍 Phase 1: Recon & Enumeration

### 1.1 Initial Discovery

```mermaid
flowchart TD
    A[Visit GitHub Pages site] --> B[3 pages: index, about, contacts]
    B --> C[Hidden /secret path found]
    C --> D[CSS references hidden/file.css]
    D --> E[No flag in DOM, source, or network]
    E --> F[Time-based hypothesis]
    F --> G[Check for dynamic content / XHR]
```

### 1.2 Site Structure

| Path | Content | Notes |
|------|---------|-------|
| `/` | Home page with hacker quote | "If you weren't a hacker, what else you would be?" |
| `/about.html` | "We are here to learn and exercise the cybersecurity muscle!!!" | |
| `/contacts.html` | Lorem ipsum filler | |
| `/secret` | "I thought you almost found me... But you didn't!!!" | References `hidden/file.css` |
| `/hidden/file.css` | CSS file | Potential steganography? |

### 1.3 Network Analysis

- No XHR/fetch requests on page load
- No WebSocket connections
- No hidden form submissions
- Static GitHub Pages — no server-side logic

---

## 🧠 Phase 2: Analysis

### 2.1 Time-Based Hypothesis

Given "time-based CTF" in description, possibilities:

| Theory | Evidence | Test |
|--------|----------|------|
| Flag appears at specific time | "Time-based" in desc | Check at different hours/minutes |
| CSS animation reveals flag | `/hidden/file.css` reference | Inspect animations/keyframes |
| JavaScript injected at runtime | No JS in source | Check DevTools at different times |
| GitHub Pages build timing | Jekyll/build process | Check repo commits |
| Client-side clock check | Time-based logic | Manipulate system time |

### 2.2 CSS File Analysis (`/hidden/file.css`)

```css
/* Standard CSS - no obvious flag */
.topnav { background-color: black; ... }
.responsive { filter: grayscale(100%); ... }
```

No embedded data, no `@keyframes` with suspicious content.

### 2.3 Page Source Comments

Checked all pages (`Ctrl+U`) for:
- `CTF{`, `flag`, `heCTF`, `picoCTF`, `hidden_flag`, `secret`
- **Nothing found** in HTML comments

---

## ⚔️ Phase 3: Exploitation Attempts

### 3.1 Time Manipulation Tests

```bash
# Check at different minutes
for min in {0..59}; do
  # Would need to actually wait or manipulate client time
  echo "Minute $min"
done
```

### 3.2 GitHub Repository Analysis

Repo: `https://github.com/amaankalia0/webexp_ht_test`

- Check commit history for flag
- Check GitHub Actions/workflows
- Check `gh-pages` branch vs `main`

### 3.3 Hidden Path Enumeration

Tested (all 404):
```
/robots.txt, /sitemap.xml, /.git/, /.git/config, /README.md
/flag.txt, /flag, /hidden, /secret, /admin, /test, /dev
/backup, /.htaccess, /web.config, /source.zip
```

### 3.4 JavaScript Console Probes

```javascript
// Check for iframes
document.querySelectorAll('iframe').forEach(f => console.log(f.src));

// Check network resources
performance.getEntriesByType('resource').forEach(r => console.log(r.name));

// Check storage
console.log(localStorage, sessionStorage);

// Search all text nodes for flag pattern
// (Ran comprehensive search - empty)
```

---

## 📊 Phase 4: Current Status

### 4.1 What We Know
- ✅ Static GitHub Pages site (3 HTML pages + CSS)
- ✅ `/secret` page exists with taunt message
- ✅ References `/hidden/file.css`
- ✅ No flag in DOM, source, network, storage, or CSS
- ✅ "Time-based" in challenge description

### 4.2 What We Need
- 🔄 Understanding of "time-based" mechanism
- 🔄 Whether flag appears at specific time
- 🔄 If repo has hidden data (commits, actions, branches)
- 🔄 If client-side JS executes conditionally

### 4.3 Next Steps
1. **Monitor repo** — watch for commits/changes
2. **Check GitHub Actions** — scheduled workflows?
3. **Test at specific times** — 00:00, 12:00, CTF start/end times
4. **Inspect CSS deeper** — steganography in whitespace/comments
5. **Check HTTP headers** — `Link`, `X-GitHub-*` headers

---

## 📚 Phase 5: Lessons Learned (So Far)

| Lesson | Application |
|--------|-------------|
| **GitHub Pages = static** | No server-side logic; flag must be in files or client-time |
| **Time-based on static site** | Either client JS checks `Date.now()`, or flag appears in repo at specific time |
| **Secret pages are breadcrumbs** | `/secret` and `/hidden/` exist to guide — not the flag itself |
| **Network tab is key** | Even static sites can load dynamic content via JS |
| **Repo metadata matters** | Commits, Actions, branches, Pages deployments |

---

## 🎨 Attack Flow Diagram

```mermaid
flowchart TD
    subgraph Recon
        R1[Visit GitHub Pages] --> R2[Enumerate pages]
        R2 --> R3[Find /secret]
        R3 --> R4[Find /hidden/file.css]
        R4 --> R5[Check all sources]
        R5 --> R6[No flag found]
    end

    subgraph Hypothesis
        H1[Time-based = client JS check] --> H2[Time-based = repo deploy schedule]
        H2 --> H3[Time-based = CSS animation]
        H3 --> H4[Flag in repo metadata]
    end

    subgraph Testing
        T1[System time manipulation] --> T2[Repo monitoring]
        T2 --> T3[GitHub Actions check]
        T3 --> T4[CSS deep inspection]
        T4 --> T5[Header analysis]
    end

    Recon --> Hypothesis --> Testing
```

---

## 📎 Files

- `recon.py` — Automated recon script
- `diagram.mmd` — Mermaid diagrams (this file)

---

> **Status**: Active reconnaissance. Flag not yet recovered.