# Turns the claude.ai artifact page into a standalone page for GitHub Pages (no Google Fonts, which are blocked in mainland China).
import sys,re
src=open(sys.argv[1]).read()
src=src.replace('<title>廖士淳作品集</title>\n','')
src=src.replace('<meta name="claude:viewport-fit-sides" content="cover">\n','')
src=re.sub(r'<link rel="preconnect"[^>]*>\n','',src)
src=re.sub(r'<link rel="stylesheet" href="https://fonts.googleapis.com[^>]*>\n','',src)
src=src.replace('--display:"Noto Serif SC","Songti SC","STSong",serif;','--display:"Songti SC","STSong","Noto Serif SC","Source Han Serif SC","SimSun",serif;')
src=src.replace('--body:"Noto Sans SC","PingFang SC","Microsoft YaHei",system-ui,sans-serif;','--body:"PingFang SC","Hiragino Sans GB","Microsoft YaHei","Noto Sans SC",system-ui,sans-serif;')
src=src.replace('--mono:"JetBrains Mono","SFMono-Regular",Menlo,monospace;','--mono:"SFMono-Regular",Menlo,Consolas,monospace;')
src=src.replace('<p class="mono">点击图片可放大</p>','<p class="mono"><a href="廖士淳_作品集.pdf" style="color:var(--accent)">下载 PDF 版</a> · 点击图片可放大</p>')
head='''<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>廖士淳作品集</title>
<meta name="description" content="廖士淳的游戏与交互设计作品集：回环镇、戏城、Nowduni、The Cradle、VITAFOM 3D 产品展示。">
<meta property="og:title" content="廖士淳作品集">
<meta property="og:description" content="游戏与交互设计作品集">
<meta property="og:image" content="img/xc_morning.jpg">
<style>body{margin:0}img{max-width:100%}</style>
'''
i=src.index('<div class="wrap">')
open(sys.argv[2],'w').write(head+src[:i]+'</head>\n<body>\n'+src[i:]+'\n</body>\n</html>\n')
