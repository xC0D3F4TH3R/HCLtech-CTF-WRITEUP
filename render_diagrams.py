#!/usr/bin/env python3
"""
Render all Mermaid diagrams to SVG/PNG
Requires: mermaid-cli (npm install -g @mermaid-js/mermaid-cli)
"""

import subprocess
import os
from pathlib import Path

REPO_ROOT = Path("/c/Users/MY LOQ/ctf-writeups")

def render_diagrams():
    """Render all .mmd files to .svg"""
    mmd_files = list(REPO_ROOT.rglob("*.mmd"))
    
    for mmd_file in mmd_files:
        svg_file = mmd_file.with_suffix(".svg")
        try:
            result = subprocess.run(
                ["mmdc", "-i", str(mmd_file), "-o", str(svg_file)],
                capture_output=True, text=True, timeout=30
            )
            if result.returncode == 0:
                print(f"✅ Rendered: {mmd_file.relative_to(REPO_ROOT)} → {svg_file.relative_to(REPO_ROOT)}")
            else:
                print(f"❌ Failed: {mmd_file.relative_to(REPO_ROOT)}")
                print(f"   stderr: {result.stderr}")
        except FileNotFoundError:
            print("⚠️  mermaid-cli (mmdc) not installed. Install with: npm install -g @mermaid-js/mermaid-cli")
            break
        except Exception as e:
            print(f"❌ Error rendering {mmd_file}: {e}")

if __name__ == "__main__":
    render_diagrams()