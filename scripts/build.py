"""Rebuild the standalone scripts from the versioned license."""
from pathlib import Path
from hashlib import sha256
import re

base=Path(__file__).resolve().parent
root=base.parent
text=(root/'ARL-1.0.txt').read_bytes()
digest=sha256(text).hexdigest()
assert digest=='371e104d406db6beb3c239f7fb1a78a236c6f11ebc29c1e89ba49f2962bf8f9b'
assert text.endswith(b'\n') and b'\r' not in text
markdown=(root/'templates/LICENSE.md').read_bytes()
assert (root/'ARL-1.0.md').read_bytes()==markdown, 'Keep the main branch and project Markdown in sync'
source=markdown.decode('utf-8')
assert max(map(len,source.splitlines()))<=76, 'Wrap repository Markdown at 76 columns'
# The repository copy may change presentation only. Compare every word and
# punctuation mark, including the notice, before embedding either edition.
plain=re.sub(r'^(?:#{1,2} |- |~~~(?:text)?$)', '', source, flags=re.M)
plain=re.sub(r'\[([^\]]+)\]\(#[a-z0-9-]+\)',r'\1',plain).replace('**','')
assert plain.split()==text.decode('utf-8').split(), 'Markdown differs from the released text'
assert markdown.startswith(b'# ') and markdown.endswith(b'\n') and b'\r' not in markdown
assert b'\nEND_ALEPHN_MARKDOWN\n' not in markdown and b'\n:ARL_MARKDOWN\n' not in markdown
md_digest=sha256(markdown).hexdigest()
checks=[]
for name in ('arl.sh','arl.bat'):
    template=(base/(name+'.in')).read_text(encoding='utf-8')
    script=template.replace('@@TERMS@@\n',text.decode('utf-8')).replace('@@SHA@@',digest)
    script=script.replace('@@MARKDOWN@@\n',markdown.decode('utf-8')).replace('@@MD_SHA@@',md_digest)
    assert script.count(text.decode())==script.count(markdown.decode())==1 and '@@' not in script
    if name.endswith('.bat'):
        script=script.replace('\n','\r\n')
    data=script.encode('utf-8')
    (root/name).write_bytes(data)
    checks.append(f'{sha256(data).hexdigest()}  {name}\n')
# Reuse the Windows file checks and backup operation from the batch template.
# Only the invocation and the source of the in-memory license bytes differ.
from base64 import b64encode
bat=(base/'arl.bat.in').read_text(encoding='utf-8')
body=re.findall(r'^ "(.*?)"(?: \^)?$',bat,re.M)
assert body[0].startswith('$ErrorActionPreference') and body[-1].startswith('} catch')
body=body[2:-1]  # An interactive PowerShell session should return or throw, never exit.
ps='\n'.join(line[1:] if line.startswith(' ') else line for line in body)
ps=ps.replace('$dir = (Get-Location).ProviderPath; $mode = $env:ARL_ACTION;',"""param([ValidateSet('new','new-md','replace')][string]$mode)
$ErrorActionPreference = 'Stop'
if (-not $mode) { throw 'Choose new, new-md or replace.' }
if ((Get-Location).Provider.Name -ne 'FileSystem') { throw 'Run this from a project directory.' }
$dir = (Get-Location).ProviderPath""")
start=ps.index('$utf = ')
end=ps.index('$sha = ',start)
# Windows PowerShell can decode a native pipeline using a legacy code page.
# Keep the transport ASCII and recover the exact UTF-8 bytes before checking them.
payload=f"""# Preserve the exact bytes of both editions through a Windows console.
if ($markdown) {{
  $data = [Convert]::FromBase64String('{b64encode(markdown).decode("ascii")}')
}} else {{
  $data = [Convert]::FromBase64String('{b64encode(text).decode("ascii")}')
}}
"""
ps=ps[:start]+payload+ps[end:]
ps=ps.replace('@@SHA@@',digest).replace('@@MD_SHA@@',md_digest).replace('exit 0','return').replace('and !$old','and -not $old')
assert '$env:ARL' not in ps and 'exit ' not in ps and '@@' not in ps
data=('# Run from a PowerShell prompt in the project root.\n'+ps.rstrip()+'\n').encode('ascii')
(root/'arl.ps1').write_bytes(data)
checks.append(f'{sha256(data).hexdigest()}  arl.ps1\n')
(root/'arl.sh').chmod(0o755)
(root/'SCRIPT-SHA256SUMS').write_bytes(''.join(checks).encode())
