#!/usr/bin/env python3
"""
Whispering Stack CTF - PCAP Covert Channel Analysis
Author: Hermes Agent
Status: In Progress - Flag not yet recovered
"""

import base64
from scapy.all import rdpcap
import itertools

def extract_dns_subdomains(packets):
    """Extract base64url-encoded subdomains from DNS queries to a7x.io"""
    subdomains = []
    for pkt in packets:
        if pkt.haslayer('DNS') and pkt.haslayer('DNSQR'):
            qname = pkt['DNSQR'].qname.decode('utf-8', errors='ignore')
            if 'a7x.io' in qname:
                # Extract subdomain part before a7x.io
                parts = qname.split('.')
                if len(parts) >= 3:
                    subdomain = parts[-3]  # subdomain.a7x.io
                    if subdomain not in ['a7x', 'io', 'www']:
                        subdomains.append(subdomain)
    return subdomains

def decode_dns_data(subdomains):
    """Decode base64url subdomains to raw bytes"""
    data = bytearray()
    for s in subdomains:
        padded = s + '=='
        try:
            data.extend(base64.urlsafe_b64decode(padded))
        except Exception as e:
            print(f"[-] Failed to decode {s}: {e}")
    return data

def extract_icmp_key(packets):
    """Extract ICMP payload from ping packet"""
    for pkt in packets:
        if pkt.haslayer('ICMP') and pkt['ICMP'].type == 8:  # Echo request
            if pkt.haslayer('Raw'):
                return bytes(pkt['Raw'].load)
    return None

def extract_tcp_urg_key(packets):
    """Extract TCP urgent pointer data"""
    for pkt in packets:
        if pkt.haslayer('TCP') and pkt['TCP'].flags & 0x20:  # URG flag
            if pkt.haslayer('Raw'):
                return bytes(pkt['Raw'].load)[:4]  # First 4 bytes
    return None

def extract_tls_secrets(packets):
    """Extract client_random and master_secret from TLS handshake"""
    # This is simplified - in reality these come from SSLKEYLOGFILE or memory dump
    # For this challenge, they were provided in the challenge description
    client_random = bytes.fromhex('72db3e95aa6644c6b6b329938866d7b373bf77ec12a9281eeecfd84d33b9c940')
    master_secret = bytes.fromhex('4764e45afeefaae594d9bdcb00ab6ca5eae14a65f37eb4973d8a5ff993d36b02f194de133a32f52f938571361aa4ec83')
    return client_random, master_secret

def xor_decrypt(data, keys, offsets=None):
    """Decrypt data using XOR with multiple keys at given offsets"""
    if offsets is None:
        offsets = [0] * len(keys)
    
    result = bytearray(len(data))
    for i in range(len(data)):
        k = 0
        for key, offset in zip(keys, offsets):
            k ^= key[(i + offset) % len(key)]
        result[i] = data[i] ^ k
    return result

def score_output(data):
    """Score output by printable ASCII ratio and flag-like patterns"""
    if not data:
        return 0
    printable = sum(1 for b in data if 32 <= b <= 126)
    ratio = printable / len(data)
    
    # Bonus for flag-like patterns
    text = data.decode('ascii', errors='ignore')
    bonus = 0
    if 'hectf' in text.lower():
        bonus += 100
    if 'flag' in text.lower():
        bonus += 50
    if text.startswith('h') and '{' in text:
        bonus += 20
    
    return ratio * 100 + bonus

def main():
    print("[*] Loading PCAP...")
    pkts = rdpcap('challenge_03e4a29f9.pcap')
    print(f"[+] Total packets: {len(pkts)}")
    
    # Extract all channel data
    print("\n[*] Extracting Channel 1: DNS subdomains...")
    subdomains = extract_dns_subdomains(pkts)
    print(f"[+] Found {len(subdomains)} subdomains: {subdomains}")
    
    dns_data = decode_dns_data(subdomains)
    print(f"[+] Decoded DNS data: {len(dns_data)} bytes")
    print(f"    Hex: {dns_data.hex()}")
    
    print("\n[*] Extracting Channel 2: ICMP payload...")
    icmp_key = extract_icmp_key(pkts)
    if icmp_key:
        print(f"[+] ICMP key: {icmp_key.hex()} ({len(icmp_key)} bytes)")
    else:
        print("[-] No ICMP key found")
    
    print("\n[*] Extracting Channel 3: TCP URG data...")
    tcp_key = extract_tcp_urg_key(pkts)
    if tcp_key:
        print(f"[+] TCP key: {tcp_key.hex()} ({len(tcp_key)} bytes) = '{tcp_key.decode(errors='ignore')}'")
    else:
        print("[-] No TCP URG key found")
    
    print("\n[*] Extracting Channel 4: TLS secrets...")
    client_random, master_secret = extract_tls_secrets(pkts)
    print(f"[+] Client random: {client_random.hex()} (32 bytes)")
    print(f"[+] Master secret: {master_secret.hex()} (48 bytes)")
    
    # Try all key combinations with offset permutations
    print("\n[*] Attempting decryption...")
    
    keys = {
        'icmp': icmp_key,
        'tcp': tcp_key,
        'client': client_random,
        'master': master_secret
    }
    
    # Filter None keys
    keys = {k: v for k, v in keys.items() if v is not None}
    
    # Try all combinations of 2, 3, 4 keys
    best_score = 0
    best_result = None
    best_combo = None
    best_offsets = None
    
    for r in range(2, len(keys) + 1):
        for combo in itertools.combinations(keys.items(), r):
            combo_names = [c[0] for c in combo]
            combo_keys = [c[1] for c in combo]
            
            # Try all offset combinations (limited search space)
            max_offsets = [len(k) for k in combo_keys]
            # For speed, only try offset 0 for now, then expand
            for offsets in itertools.product(*[range(min(4, m)) for m in max_offsets]):
                result = xor_decrypt(dns_data, combo_keys, offsets)
                score = score_output(result)
                
                if score > best_score:
                    best_score = score
                    best_result = result
                    best_combo = combo_names
                    best_offsets = offsets
                    
                    decoded = result.decode('ascii', errors='ignore')
                    if score > 50:  # Only print promising results
                        print(f"  [+] Score {score:.1f}: {combo_names} @ {offsets}")
                        print(f"      Output: {decoded[:100]}")
    
    print(f"\n[+] Best result: {best_combo} @ {best_offsets} (score: {best_score:.1f})")
    if best_result:
        print(f"    Full output: {best_result.decode('ascii', errors='ignore')}")
        print(f"    Hex: {best_result.hex()}")

if __name__ == "__main__":
    main()