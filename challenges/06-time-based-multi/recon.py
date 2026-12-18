#!/usr/bin/env python3
"""
Time-Based Multi-Stage CTF - Automated Recon
Author: Hermes Agent
Status: In Progress - Flag not yet recovered
"""

import requests
import re
from urllib.parse import urljoin

BASE_URL = "https://amaankalia0.github.io/webexp_ht_test/"

PATHS_TO_CHECK = [
    "", "index.html", "about.html", "contacts.html",
    "secret", "hidden/file.css",
    "robots.txt", "sitemap.xml", ".git/config", "README.md",
    "flag.txt", "flag", "hidden", "admin", "test", "dev",
    "backup", ".htaccess", "web.config", "source.zip"
]

def check_path(path):
    """Check a single path"""
    url = urljoin(BASE_URL, path)
    try:
        resp = requests.get(url, timeout=10, allow_redirects=False)
        return {
            "path": path,
            "url": url,
            "status": resp.status_code,
            "length": len(resp.text),
            "headers": dict(resp.headers),
            "has_flag": bool(re.search(r'(CTF|heCTF|flag)\{[^}]+\}', resp.text, re.IGNORECASE))
        }
    except Exception as e:
        return {"path": path, "url": url, "error": str(e)}

def check_github_repo():
    """Check GitHub repo for clues"""
    repo_api = "https://api.github.com/repos/amaankalia0/webexp_ht_test"
    try:
        # Repo info
        resp = requests.get(repo_api, timeout=10)
        repo = resp.json()
        
        # Commits
        commits = requests.get(f"{repo_api}/commits", timeout=10).json()
        
        # Branches
        branches = requests.get(f"{repo_api}/branches", timeout=10).json()
        
        # Workflows (if public)
        workflows = requests.get(f"{repo_api}/actions/workflows", timeout=10).json()
        
        return {
            "repo": repo,
            "commits": commits[:5],  # Last 5
            "branches": branches,
            "workflows": workflows
        }
    except Exception as e:
        return {"error": str(e)}

def search_all_text_for_flag(text, source):
    """Search text for flag patterns"""
    patterns = [
        r'heCTF\{[^}]+\}',
        r'CTF\{[^}]+\}',
        r'flag\{[^}]+\}',
        r'picoCTF\{[^}]+\}',
        r'hidden_flag["\']?\s*[:=]\s*["\'][^"\']+["\']',
        r'secret["\']?\s*[:=]\s*["\'][^"\']+["\']'
    ]
    
    for pattern in patterns:
        matches = re.findall(pattern, text, re.IGNORECASE)
        if matches:
            print(f"[!] FLAG PATTERN in {source}: {matches}")
            return matches
    return []

def main():
    print("[*] Starting Time-Based CTF Recon...")
    
    # 1. Check all known paths
    print("\n[*] Checking site paths...")
    for path in PATHS_TO_CHECK:
        result = check_path(path)
        if "error" in result:
            print(f"  [-] {path}: ERROR - {result['error']}")
        else:
            flag_icon = " 🚩" if result["has_flag"] else ""
            print(f"  [{result['status']}] {path} ({result['length']} bytes){flag_icon}")
            
            # Deep search for flag patterns
            if result["status"] == 200:
                resp = requests.get(result["url"])
                search_all_text_for_flag(resp.text, path)
    
    # 2. Check GitHub repo
    print("\n[*] Checking GitHub repository...")
    repo_info = check_github_repo()
    if "error" not in repo_info:
        print(f"  Repo: {repo_info['repo'].get('full_name')}")
        print(f"  Description: {repo_info['repo'].get('description')}")
        print(f"  Default branch: {repo_info['repo'].get('default_branch')}")
        print(f"  Commits: {len(repo_info['commits'])} recent")
        for commit in repo_info['commits'][:3]:
            msg = commit['commit']['message'].split('\n')[0]
            print(f"    - {commit['sha'][:7]}: {msg}")
        print(f"  Branches: {[b['name'] for b in repo_info['branches']]}")
    else:
        print(f"  [-] Repo check failed: {repo_info['error']}")
    
    # 3. Check for time-based patterns in headers
    print("\n[*] Checking HTTP headers for time clues...")
    resp = requests.get(BASE_URL)
    time_headers = [k for k in resp.headers.keys() if 'time' in k.lower() or 'date' in k.lower() or 'age' in k.lower() or 'expire' in k.lower() or 'cache' in k.lower()]
    for h in time_headers:
        print(f"  {h}: {resp.headers[h]}")
    
    # Check Last-Modified on CSS
    css_resp = requests.get(urljoin(BASE_URL, "hidden/file.css"))
    if 'Last-Modified' in css_resp.headers:
        print(f"  CSS Last-Modified: {css_resp.headers['Last-Modified']}")
    if 'ETag' in css_resp.headers:
        print(f"  CSS ETag: {css_resp.headers['ETag']}")
    
    print("\n[*] Recon complete. Analyze results for time-based patterns.")

if __name__ == "__main__":
    main()