"""Convert a lesson .md (TB University block format) to {min, html, quiz}."""
import re,random,markdown
def md(t): return markdown.markdown(t.strip('\n'),extensions=['tables','fenced_code','sane_lists'])
def inline(t):
    h=md(t); return re.sub(r'^<p>|</p>$','',h.strip())
def convert(text,figs,seed):
    lines=text.split('\n'); m=re.match(r'minutes:\s*(\d+)',lines[0]); assert m,'minutes line'
    out=[]; buf=[]; quiz=[]; i=1
    def flush():
        if ''.join(buf).strip(): out.append(md('\n'.join(buf)))
        buf.clear()
    while i<len(lines):
        ln=lines[i]
        if ln.startswith(':::') and ln.strip()!=':::':
            flush(); head=ln[3:].strip(); kind,_,rest=head.partition(' '); body=[]; i+=1
            while lines[i].strip()!=':::':
                assert not lines[i].startswith(':::'),'nested block near: '+lines[i]
                body.append(lines[i]); i+=1
            b='\n'.join(body)
            if kind=='objectives': out.append('<div class="lv-obj"><h2>What you will be able to do</h2>%s</div>'%md(b))
            elif kind=='diagram':
                name,_,cap=rest.partition('|'); name=name.strip()
                out.append('<figure class="lv-fig">%s<figcaption>%s</figcaption></figure>'%(figs[name],inline(cap.strip())))
            elif kind in('example','lab','field','reflect'):
                cls={'example':'ex','lab':'lab','field':'fld','reflect':'ref'}[kind]
                out.append('<aside class="lv-box %s"><h3>%s</h3>%s</aside>'%(cls,inline(rest),md(b)))
            elif kind=='takeaways': out.append('<aside class="lv-box tk"><h3>Key takeaways</h3>%s</aside>'%md(b))
            elif kind=='practice':
                qs=re.findall(r'^Q:\s*(.+)\nA:\s*(.+)$',b,re.M)
                assert qs and len(qs)==b.count('\nQ:')+b.startswith('Q:'),'practice Q/A mismatch'
                h='<section class="lv-prac"><h2>Practice problems</h2><p class="lv-note">Try each one on paper first, then open the answer.</p>'
                for k,(q,a) in enumerate(qs,1): h+='<details><summary><span class="n">%d.</span> %s</summary><div class="ans"><p>%s</p></div></details>'%(k,inline(q),inline(a))
                out.append(h+'</section>')
            elif kind=='quiz':
                rnd=random.Random(seed); rows=[r for r in body if r.strip()]; pos=[0,1,2,3]*((len(rows)+3)//4); rnd.shuffle(pos)
                for r,p in zip(rows,pos):
                    parts=[x.strip() for x in r.split('|')]; assert len(parts)==3,'quiz pipes: '+r
                    opts=[x.strip() for x in parts[1].split(';')]; assert len(opts)==4,'quiz options: '+r
                    o=opts[1:]; o.insert(p,opts[0]); quiz.append({"q":parts[0],"o":o,"c":p,"e":parts[2]})
            else: raise ValueError('unknown block '+kind)
        else: buf.append(ln)
        i+=1
    flush()
    return {"min":int(m.group(1)),"html":''.join(out),"quiz":quiz}
