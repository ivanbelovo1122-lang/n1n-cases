# -*- coding: utf-8 -*-
"""Собирает dist/index.html: картинки из img/ зашиваются в data:URI.
Итог не зависит от пути размещения — работает и в подпапке без слеша."""
import base64, os, re, io

src = open('index.html', encoding='utf-8').read()

def inline(m):
    path = m.group(1)
    with open(path, 'rb') as f:
        b64 = base64.b64encode(f.read()).decode('ascii')
    return 'data:image/webp;base64,' + b64

out = re.sub(r'(?<=["\'])(img/[\w.-]+\.webp)(?=["\'])', inline, src)
os.makedirs('dist', exist_ok=True)
open('dist/index.html', 'w', encoding='utf-8').write(out)
print('dist/index.html', round(os.path.getsize('dist/index.html')/1024), 'KB')
print('осталось ссылок на img/:', len(re.findall(r'["\']img/', out)))
