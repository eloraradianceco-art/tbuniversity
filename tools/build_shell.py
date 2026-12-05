#!/usr/bin/env python3
"""Build a new degree shell from an existing published course page (template) and a spec file.
Usage: python3 tools/build_shell.py tools/specs/<slug>.py   (run from repo root)"""
import sys,json,re,runpy,random,os
sp=runpy.run_path(sys.argv[1]); S=lambda k:sp[k]
root=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T=open(root+'/courses/accounting-degree/index.html').read()
OLD_T='Accounting & Taxation'; OLD_S='accounting-degree'
cur=[{"year":y,"title":t,"semesters":[{"term":term,"courses":[{"code":c,"title":ti,"credits":3,"desc":d,"concepts":k} for c,ti,d,k in cs]} for term,cs in sems]} for y,t,sems in S('YEARS')]
codes=[c['code'] for y in cur for s in y['semesters'] for c in s['courses']]
terms=[k for y in cur for s in y['semesters'] for c in s['courses'] for k in c['concepts']]
assert len(codes)==24 and len(set(codes))==24, codes
assert len(terms)==96 and len(set(terms))==96, [t for t in terms if terms.count(t)>1]
G=S('GLOSS'); assert set(G)==set(terms), (set(terms)-set(G), set(G)-set(terms))
G={t:G[t] for t in terms}
rnd=random.Random(7); pos=[0,1,2,3]*6; rnd.shuffle(pos); Q={}
assert [q[0] for q in S('QUIZ')]==codes
for (code,q,c,w1,w2,w3,e),p in zip(S('QUIZ'),pos):
    o=[w1,w2,w3]; o.insert(p,c); Q[code]={"question":q,"options":o,"correctIndex":p,"explanation":e}
def sub(src,start,end,new):
    i=src.index(start); j=src.index(end,i); return src[:i]+new+src[j:]
dj=lambda o: json.dumps(o,ensure_ascii=False).replace('</','<\\/')
T=sub(T,'const CURRICULUM = ',';\nconst GLOSSARY','const CURRICULUM = '+dj(cur))
T=sub(T,'const GLOSSARY = ',';\nconst QUIZ','const GLOSSARY = '+dj(G))
i=T.index('const QUIZ = '); j=T.index(';\n',i); T=T[:i]+'const QUIZ = '+dj(Q)+T[j:]
i=T.index('const LESSONS = '); j=T.index(';\n/* ---------- Lessons',i); T=T[:i]+'const LESSONS = {}'+T[j:]
T=sub(T,'<p class="subtitle">','</p>','<p class="subtitle">'+S('SUBTITLE'))
assert T.count(OLD_T)==2 and T.count(OLD_S)==2, (T.count(OLD_T),T.count(OLD_S))
T=T.replace(OLD_T,S('TITLE')).replace(OLD_S,S('SLUG'))
T=T.replace("window.TBU_MOTIF='ledger'","window.TBU_MOTIF='%s'"%S('MOTIF'))
MOTIFS=runpy.run_path(root+'/tools/motifs.py')['MOTIFS']
def add_motifs(src):
    for name,js in MOTIFS.items():
        if re.search(r'\n\s+%s:function'%name,src): continue
        k=src.index('ledger:function(){'); e=src.index("'}",k)+2
        src=src[:e]+",\n  %s:function(){return '%s'}"%(name,js)+src[e:]
    return src
T=add_motifs(T)
os.makedirs(root+'/courses/'+S('SLUG'),exist_ok=True)
open(root+'/courses/%s/index.html'%S('SLUG'),'w').write(T)
# landing
L=open(root+'/index.html').read()
if '"slug": "%s"'%S('SLUG') not in L:
    entry={"slug":S('SLUG'),"title":S('TITLE'),"section":"degree","blurb":S('BLURB'),"tags":["Degree","Quizzes","Flashcards"],"soon":False,"category":S('CATEGORY')}
    k=L.index('{"slug": "%s"'%sp.get('AFTER','swift-degree')); e=L.index('}',k)+1
    L=L[:e]+', '+json.dumps(entry,ensure_ascii=False)+L[e:]
    L=L.replace("'accounting-degree':'ledger'","'accounting-degree':'ledger','%s':'%s'"%(S('SLUG'),S('MOTIF')))
L=add_motifs(L)
open(root+'/index.html','w').write(L)
print('built',S('SLUG'),len(T),'spread',[pos.count(x) for x in range(4)])
