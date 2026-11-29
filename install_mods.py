#!/usr/bin/env python3
# Downloads every mod in mods.json into a Minecraft mods folder and checks each file's SHA-1.
#   python3 install_mods.py "<path to the profile's mods folder>"
import json, sys, os, hashlib, urllib.request
here = os.path.dirname(os.path.abspath(__file__))
dest = sys.argv[1] if len(sys.argv) > 1 else None
if not dest: sys.exit('usage: python3 install_mods.py "<mods folder>"')
os.makedirs(dest, exist_ok=True)
pack = json.load(open(os.path.join(here, 'mods.json')))
bad = 0
for m in pack['mods']:
    out = os.path.join(dest, m['file'])
    if os.path.exists(out) and hashlib.sha1(open(out, 'rb').read()).hexdigest() == m['sha1']:
        print('ok      ', m['file']); continue
    req = urllib.request.Request(m['url'], headers={'User-Agent': 'frostlands-test-pack/1'})
    data = urllib.request.urlopen(req, timeout=120).read()
    if hashlib.sha1(data).hexdigest() != m['sha1']:
        print('MISMATCH', m['file']); bad += 1; continue
    open(out, 'wb').write(data); print('got     ', m['file'])
print('done' if not bad else f'{bad} file(s) did not match: do not use them')
