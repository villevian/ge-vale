"""Page builder for the C1 lessons (Outcomes Advanced). Shared look: lessons/lesson.css (mint), logic: lessons/lesson.js."""
import json,re,html,os,hashlib
from photos import img,url,credits,USED,P
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","lessons","")
CODE="061f7846dcaf92857760d7e0cfc66608"
H={};HINT={}
SHORT={"Reinforcing, emphasizing and exemplifying a point":"Making a point","Intensifying adverbs and adjectives":"Intensifiers","Two conversations about cities":"Two conversations","Passive structures for plans and predictions":"Passive for plans","Folklore, rumours and derelict buildings":"Folklore and rumours"}
def reset(): H.clear();HINT.clear();USED.clear()
def key(k,a,hint,mode="eq",show=None): H[k]={"a":a,"m":mode,"s":show or a[0]};HINT[k]=hint
def inp(k,w=200,lab="answer"): return f'<input class="g" data-k="{k}" style="width:{w}px" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="{lab}">'
def fb(*ks): return "".join(f'<div class="fb" id="fb_{k}"></div>' for k in ks)
def ctl(p): return f'<div class="reveal-wrap"><div><button class="chk" type="button" data-check="{p}">Check answers</button><span class="score" id="r_{p}" aria-live="polite"></span></div><button class="reveal-btn" type="button" data-show="{p}" hidden>Show answers</button></div>'
def ta(k,ph="Your notes"): return f'<textarea class="g notes" data-k="{k}" placeholder="{ph}" aria-label="Your answer"></textarea>'
def model(k,t,head="Sample answer"): return f'<div class="reveal-wrap"><button class="reveal-btn" type="button" data-model="{k}">Compare with a sample answer</button></div><div class="answers" id="m_{k}"><div class="answers-head">{head}</div>{t}</div>'
def T(n,t): return f'<p class="ins"><b class="x">{n}</b>{t}</p>'
def ql(xs): return '<ol class="ql">'+"".join(f"<li>{x}</li>" for x in xs)+'</ol>'
def left(badge,title,items,intro=""): return f'<div class="warmup"><div class="warmup-head"><span class="warmup-badge">{badge}</span><span class="warmup-title">{title}</span></div>'+(f'<p class="warmup-intro">{intro}</p>' if intro else "")+'<div class="strategy">'+"".join(f'<div class="strat-card"><div class="strat-num">{i}</div><div class="strat-text">{x}</div></div>' for i,x in enumerate(items,1))+'</div></div>'
def lines(p,items,ph=""):
    "open questions: one field under each"
    return '<div class="gl">'+"".join(f'<label><b class="n">{i}</b>{t}<textarea class="g notes" style="min-height:52px" data-k="{p}_{i}" placeholder="{ph}"></textarea></label>' for i,t in enumerate(items,1))+'</div>'
def gaps(p,items,w=200,start=1):
    "items: (text with ___ , [answers per gap], hint[, mode[, shown]])"
    o=""
    for i,it in enumerate(items,start):
        t,a,h=it[:3];m=it[3] if len(it)>3 else "eq";sh=it[4] if len(it)>4 else None;ks=[]
        for g,ans in enumerate(a):
            k=f"{p}_{i}"+("" if len(a)==1 else "ab"[g]);ks.append(k);key(k,ans,h,m,sh);t=t.replace("___",inp(k,w,f"sentence {i}"),1)
        o+=f'<div class="row"><span class="w">{i}</span>{t}{fb(*ks)}</div>'
    return f'<div class="rows">{o}</div>'
def pic(f,alt,cap=""): return f'<figure class="pic"><img src="img/{f}" alt="{alt}">'+(f'<figcaption>{cap}</figcaption>' if cap else "")+'</figure>'
def aud(f,title):
    if os.path.exists(R+"audio/"+f): return f'<div class="noaud"><b>▶ {title}</b><audio controls preload="metadata" src="audio/{f}" style="display:block;width:100%;margin-top:10px"></audio></div>'
    return f'<div class="noaud"><b>▶ {title}</b><br>The recording isn’t on the page yet. Until it is, play it from your book’s audio.</div>'
def opt(k,vals): return f'<input class="g hid" data-k="{k}" aria-hidden="true" tabindex="-1"><span class="opts">'+"".join(f'<button type="button" class="opt" data-for="{k}" data-v="{v}" aria-pressed="false">{t}</button>' for v,t in vals)+'</span>'
def gbox(title,body): return f'<div class="grammar-box"><div class="grammar-label">Grammar</div><div class="grammar-title">{title}</div>{body}</div>'
def band(ph):
    ph=[x for x in ph if not x.startswith("-")]
    return "" if not ph else f'<div class="band b{len(ph)}">'+"".join(f'<figure>{img(x,1280)}<figcaption>{P[x]["alt"]}</figcaption></figure>' for x in ph)+'</div>'
def thumb(ph,m): return img(ph[0].lstrip("-"),330).replace('alt="','alt="" data-t="') if ph else f'<img src="img/{m["hero"]}" alt="">'
def ver(f): return hashlib.md5(open(R+f,"rb").read()).hexdigest()[:8]
def build(m,S,V,out):
    def cards(b):
        p=re.split(r'<p class="ins"><b class="x">([^<]+)</b>(.*?)</p>',b,flags=re.S);o=p[0]
        for n,t,c in zip(p[1::3],p[2::3],p[3::3]): o+=f'<article class="exercise-card"><div class="ex-head"><span class="ex-num">{n}</span><div class="ex-instr">{t}</div></div>{c}</article>'
        return o
    nav="".join(f'<button type="button" data-s="{i}" aria-label="Step {i}: {html.escape(s[1])}">{thumb(s[4],m)}<span><small>{i}</small>{html.escape(SHORT.get(s[1],s[1]))}</span></button>' for i,s in enumerate(S,1));secs=""
    for i,(kind,t,lf,b,ph) in enumerate(S,1):
        foot='<div id="warn" class="warn" hidden></div><button class="btn btn-primary" type="button" id="submit">Finish the lesson</button><div class="done" id="done" hidden>Done ✓ Everything is saved.</div>' if i==len(S) else f'<button class="btn btn-primary" type="button" data-next="{i+1}">Next step: {S[i][1]} →</button>'
        l=f'<div class="work-area-left">{lf}</div>' if lf else ''
        secs+=f'<section id="s{i}" class="sec"><div class="section-head"><span class="section-kind">{kind}</span><h2 class="section-sub" tabindex="-1"><b>{t}</b></h2></div>{band(ph)}<div class="work-area{"" if lf else " one"}">{l}<div class="work-area-right">{cards(b)}<div class="foot">{foot}</div></div></div></section>'
    voc='<button id="vb" hidden></button><div id="vp" hidden></div>' if not V else '<section class="vocab-toggle-wrap"><button class="vocab-toggle-btn" id="vb" type="button" aria-expanded="false" aria-controls="vp"><span class="vt-icon">📖</span><span class="vt-label">Key vocabulary for this lesson</span><span class="vt-count">'+" + ".join(h.lower() for h,_ in V)+'</span><span class="vt-arrow">▾</span></button><div class="vocab-toggle-panel" id="vp" hidden>'+"".join(f'<div class="vt-group"><div class="vt-group-head">{h}</div><div class="vt-list">'+"".join(f'<div class="vt-item"><span class="vt-word">{w}</span> <span class="vt-ipa">/{i}/</span> <span class="vt-gloss">{g}</span></div>' for w,i,g in l)+'</div></div>' for h,l in V)+'</div></section>'
    cfg=json.dumps(dict(lesson=m["lesson"],code=CODE,key=H,hint=HINT),ensure_ascii=False).replace("<","\\u003c")
    pg=f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>{m["num"]} · {m["h1"]}</title><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet"><link rel="stylesheet" href="lesson.css?v={ver("lesson.css")}"></head><body class="layout-horizontal">
<nav class="crumb" aria-label="You are here"><div class="crumb-left"><span>{m["unit"]}</span><span class="crumb-sep">›</span><span class="crumb-current">{m["num"]}</span></div><div class="crumb-left"><span class="st" id="st" role="status">Loading…</span><a class="btn btn-primary home" href="../index.html">🏠 My dashboard</a></div></nav>
<header class="hero"><img src="img/{m["hero"]}" alt="{m["heroalt"]}" style="object-position:{m.get("pos","50% 60%")}"><div class="hero-in"><div class="hero-t"><div class="lesson-tag"><span class="lesson-tag-num">{m["num"]}</span><span class="lesson-tag-section">C1 · Outcomes Advanced</span></div><h1 class="lesson-title">{m["h1"]}</h1></div>
<aside class="lesson-outcomes"><div class="lesson-outcomes-label">{m["outl"]}</div><ul>{"".join(f'<li>{x}</li>' for x in m["out"])}</ul></aside></div></header>
<div class="tcom" id="tcom" hidden><b>Comment</b><div id="tcomt"></div></div>{voc}<nav class="steps" aria-label="Steps">{nav}</nav><main>{secs}</main>{credits()}<p class="foot-credit">Valentyna Hordiienko · Middle Learning Architect</p><script type="application/json" id="cfg">{cfg}</script><script src="lesson.js?v={ver("lesson.js")}"></script></body></html>'''
    open(R+out,"w",encoding="utf8").write(pg);print(out,len(pg),len(H),"keys")
