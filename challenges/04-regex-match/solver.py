#!/usr/bin/env python3
"""
Regex CTF-09 Solver - Client-side vs Server-side validation bypass
Author: Hermes Agent
Flag: heCTF{r3g3x_m4tch1ng_m4st3r_xhuecluzrnf}
"""

import requests
import base64
import json
import re

BASE_URL = "https://regex-ctf-09.vercel.app"

def get_decoy_pattern():
    """Extract and decode the client-side decoy pattern from the page"""
    # The pattern is base64 encoded in the page
    encoded = "XnVyUEdTXHsoPz0uKltuLW1OLU1dKSg/PS4qXHEpKD89LipfKVtuLW1OLU1ccV9dezEwLH1cfSQ="
    decoded = base64.b64decode(encoded).decode('utf-8')
    print(f"[+] Decoy pattern (client-side): {decoded}")
    return decoded

def get_real_pattern():
    """Fetch the actual server-side validation pattern"""
    resp = requests.get(f"{BASE_URL}/pattern")
    data = resp.json()
    # The pattern has escaped backslashes in JSON
    pattern = data['pattern']
    print(f"[+] Real pattern (server-side): {pattern}")
    return pattern

def test_input(input_str):
    """Test an input against the server validation endpoint"""
    resp = requests.post(f"{BASE_URL}/check", 
                        headers={"Content-Type": "application/json"},
                        json={"input": input_str})
    return resp.json()

def solve():
    print("[*] Starting Regex CTF-09 solver...")
    
    # 1. Show the decoy pattern (for educational purposes)
    get_decoy_pattern()
    
    # 2. Get the real server-side pattern
    real_pattern = get_real_pattern()
    
    # 3. Craft valid inputs for the real pattern
    # Pattern: ^heCTF\{(?=.*[a-zA-Z])(?=.*\d)(?=.*_)[a-zA-Z\d_]{10,}\}$
    # Need: heCTF{...} with >=1 letter, >=1 digit, >=1 underscore, 10+ alnum/underscore chars
    
    test_cases = [
        "heCTF{abcdefghij1_}",     # 11 letters + 1 digit + 1 _ = 13 chars ✓
        "heCTF{abcdefghi1_}",      # 10 letters + 1 digit + 1 _ = 12 chars ✓
        "heCTF{abcdefgh1_}",       # 9 letters + 1 digit + 1 _ = 11 chars ✓
        "heCTF{abcdefg1_}",        # 8 letters + 1 digit + 1 _ = 10 chars ✓
        "heCTF{abcdef1_}",         # 7 letters + 1 digit + 1 _ = 9 chars ✗
    ]
    
    print("\n[+] Testing candidates against server...")
    for test_input_str in test_cases:
        result = test_input(test_input_str)
        status = "✓ SUCCESS" if result.get('success') else "✗ FAIL"
        print(f"  {test_input_str}: {status} - {result.get('message', '')[:60]}")
        
        if result.get('success') and 'flag' in result:
            flag = result['flag']
            print(f"\n[+] FLAG FOUND: {flag}")
            return flag
    
    print("[-] No valid input found")
    return None

if __name__ == "__main__":
    solve()