#!/usr/bin/env python3
"""鋒哥飛行自己的縮網址：python3 tools/golink.py 代碼 原網址 [標題]
產生 go/代碼/index.html，推上 gh-pages 後網址是
https://hsiaotwuav-droid.github.io/fengge-flight-media/go/代碼/"""
import sys, os, html, re
code, url = sys.argv[1], sys.argv[2]
title = sys.argv[3] if len(sys.argv) > 3 else '原文連結'
assert re.fullmatch(r'[a-z0-9-]{2,20}', code), '代碼只能用小寫英文、數字、減號'
assert url.startswith('https://') or url.startswith('http://'), '網址要 http 開頭'
u, t = html.escape(url, quote=True), html.escape(title)
os.makedirs(f'go/{code}', exist_ok=True)
open(f'go/{code}/index.html', 'w', encoding='utf-8').write(f'''<!DOCTYPE html>
<html lang="zh-Hant"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>{t}｜鋒哥飛行</title>
<meta property="og:title" content="{t}">
<meta property="og:url" content="{u}">
<link rel="canonical" href="{u}">
<meta http-equiv="refresh" content="0; url={u}">
<script>location.replace({url!r});</script>
</head><body style="font-family:sans-serif;padding:24px">
<p>正在前往：<a href="{u}">{t}</a></p>
<p>沒有自動跳轉的話，請點上面的連結。</p>
</body></html>
''')
with open('go/links.tsv', 'a', encoding='utf-8') as f:
    f.write(f'{code}\t{url}\t{title}\n')
print(f'https://hsiaotwuav-droid.github.io/fengge-flight-media/go/{code}/')
