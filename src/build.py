# 用法：python3 src/build.py  → 產生 src/artifact.html（預覽用）和 index.html（部署用）
import base64, subprocess, os, tempfile
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
tmp = os.path.join(tempfile.mkdtemp(), 'a.jpg')
subprocess.run(['sips', '-Z', '176', '-s', 'format', 'jpeg', '-s', 'formatOptions', '85', os.path.join(root, 'avatar.png'), '--out', tmp], check=True, capture_output=True)
b = base64.b64encode(open(tmp, 'rb').read()).decode()
p = open(os.path.join(here, 'page.html')).read().replace('{{AVATAR}}', 'data:image/jpeg;base64,' + b)
import re
img = lambda f: 'data:image/webp;base64,' + base64.b64encode(open(os.path.join(here, 'assistant', f), 'rb').read()).decode()
p = p.replace('{{SKY}}', img('sky.webp')).replace('{{FACE}}', img('face.webp'))
p = re.sub(r'\{\{T:([A-Za-z0-9_-]+)\}\}', lambda m: 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join(here, 'thumbs', m.group(1) + '.jpg'), 'rb').read()).decode(), p)
open(os.path.join(here, 'artifact.html'), 'w').write(p)
head, body = p.split('<div class="sky"', 1)
head = head.replace('<title>Money in Tokyo 連結主頁</title>', '<title>Money in Tokyo｜Josh</title>').replace('<meta name="claude:viewport-fit-sides" content="cover">\n', '')
full = '''<!doctype html>
<html lang="zh-Hant">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="description" content="Money in Tokyo 社區：進出場點位分享、時事行情分析、1 對 1 解答、內部教學手冊、直播提醒。">
<meta property="og:title" content="Money in Tokyo｜Josh">
<meta property="og:description" content="24 小時行情，陪你抓住機會。">
<meta property="og:image" content="https://moneyintokyo-hub.github.io/avatar.png">
<meta property="og:url" content="https://moneyintokyo-hub.github.io/">
<meta name="theme-color" content="#090807">
<link rel="icon" href="avatar.png">
''' + head + '</head>\n<body>\n<div class="sky"' + body + '</body>\n</html>\n'
open(os.path.join(root, 'index.html'), 'w').write(full)
print('ok', len(p))
