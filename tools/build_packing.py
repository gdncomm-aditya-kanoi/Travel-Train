#!/usr/bin/env python3
"""Build plans/sri-lanka-packing.html: content.html is encrypted (AES-256-CBC, PBKDF2) and unlocked in the browser.
Usage: python3 -I tools/build_packing.py PASSWORD"""
import base64, os, subprocess, sys
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pw = sys.argv[1]
body = open(os.path.join(root, "tools/packing/content.html"), encoding="utf-8").read()
ITER = 200000
enc = subprocess.run(["openssl", "enc", "-aes-256-cbc", "-pbkdf2", "-iter", str(ITER), "-md", "sha256", "-salt", "-a", "-A", "-pass", "env:PKPW"],
                     input=("OK:" + body).encode(), capture_output=True, check=True, env={**os.environ, "PKPW": pw}).stdout.decode()
page = open(os.path.join(root, "tools/packing/shell.html"), encoding="utf-8").read().replace("@@BLOB@@", enc).replace("@@ITER@@", str(ITER))
open(os.path.join(root, "plans/sri-lanka-packing.html"), "w", encoding="utf-8").write(page)
print("ok", len(enc))
