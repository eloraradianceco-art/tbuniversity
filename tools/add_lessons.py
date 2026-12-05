#!/usr/bin/env python3
"""Inject lessons from tools/lessons/<slug>/*.md into courses/<slug>/index.html, audit them, and sync landing tags + README.
Usage (repo root): python3 tools/add_lessons.py <slug>"""
import sys,os,re,json,glob,runpy
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from md2lesson import convert
slug=sys.argv[1]; root=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); d=root+'/tools/lessons/'+slug
figs={}
for f in sorted(glob.glob(d+'/figs*.py')): figs.update(runpy.run_path(f)['FIGS'])
page=root+'/courses/%s/index.html'%slug; T=open(page).read()
i=T.index('const LESSONS = ')+16; j=T.index(';\n/* ---------- Lessons',i); L=json.loads(T[i:j].replace('<\\/','</'))
a=T.index('const CURRICULUM = ')+19; cur=json.loads(T[a:T.index(';\nconst GLOSSARY',a)].replace('<\\/','</'))
concepts={c['code']:c['concepts'] for y in cur for s in y['semesters'] for c in s['courses']}
bad=0; words=0
for f in sorted(glob.glob(d+'/*.md')):
    code=os.path.basename(f)[:-3].replace('_',' '); src=open(f).read(); p=[]
    try: les=convert(src,figs,seed=code)
    except Exception as e: print(code,'CONVERT FAIL',e); bad+=1; continue
    h=les['html']; words+=len(re.sub(r'<[^>]+>',' ',h).split())
    if len(les['quiz'])!=10: p.append('quiz %d'%len(les['quiz']))
    if h.count('<details>')<8: p.append('practice <8')
    if h.count('lv-box ex')+h.count('lv-box lab')<3: p.append('examples <3')
    if 'lv-fig' not in h: p.append('no figure')
    for need in('lv-obj','lv-box fld','lv-box ref','lv-box tk','Go deeper','Question to sit with'):
        if need not in h: p.append('missing '+need)
    if 'study aid' not in src: p.append('no caution')
    if re.search('[\u2013\u2014]|&nbsp;',src): p.append('dash/nbsp')
    if '**' in re.sub(r'<pre>.*?</pre>','',h,flags=re.S): p.append('stray **')
    import html as _h; bold=_h.unescape(' || '.join(re.findall(r'<strong>(.*?)</strong>',h))).lower()
    for t in concepts.get(code,[]):
        if t.lower() not in bold: p.append('term not bold: '+t)
    if code not in concepts: p.append('unknown code')
    if p: print(code,p); bad+=1
    L[code]=les
T=T[:i]+json.dumps(L,ensure_ascii=False).replace('</','<\\/')+T[j:]
open(page,'w').write(T)
n=len(L); tot=len(concepts)
title=re.search(r'<title>(.*?) —',T).group(1).replace('&amp;','&')
# landing tag
P=root+'/index.html'; S=open(P).read(); k=S.index('{"slug": "%s"'%slug); e=S.index('}',k); ent=S[k:e]
if n and '"Lessons"' not in ent: ent=ent.replace('"tags": ["Degree", ','"tags": ["Degree", "Lessons", '); S=S[:k]+ent+S[e:]; open(P,'w').write(S)
# README
R=root+'/README.md'; s=open(R).read(); item='%s (%d of %d courses)'%(title,n,tot)
if re.search(re.escape(title)+r' \(\d+ of \d+ courses\)',s): s=re.sub(re.escape(title)+r' \(\d+ of \d+ courses\)',item,s)
elif n: s=re.sub(r'(Currently available: .*?courses\))(\n|$)',lambda m:m.group(1)+', '+item+m.group(2),s,count=1)
open(R,'w').write(s)
print('lessons',n,'of',tot,'| words(all md this run)',words,'| figs',len(figs),'| bad',bad)
