"""Atualiza o hash sha256 do script inline na CSP de google/index.html."""
import base64
import hashlib
import pathlib
import re

page = pathlib.Path(__file__).with_name('google') / 'index.html'
html = page.read_text(encoding='utf-8')
script = re.search(r'<script>(.*?)</script>', html, re.S).group(1)
digest = base64.b64encode(hashlib.sha256(script.encode('utf-8')).digest()).decode()
html = re.sub(r"script-src 'sha256-[^']*'", f"script-src 'sha256-{digest}'", html)
page.write_text(html, encoding='utf-8', newline='\n')
print('sha256-' + digest)
