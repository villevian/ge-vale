"""Builds index.html and feedback/index.html from the design of villevian/ge-tamara.
Run: python3 build_home.py ../ge-tamara     To open a lesson: edit OPEN below, then run again."""
import json,re,sys,os,time
SRC=sys.argv[1] if len(sys.argv)>1 else "../ge-tamara"
OUT=os.path.dirname(os.path.abspath(__file__))
CODE="061f7846dcaf92857760d7e0cfc66608"

# lesson number -> list of (page id, chip name, file)
OPEN={"1A":[("opener","Unit 1 opener","lessons/opener-1.html"),("in-class","Lesson","lessons/class-1a.html")],
 "1B":[("in-class","Lesson","lessons/class-1b.html")],
 "1C":[("in-class","Lesson","lessons/class-1c.html")]}

U=[("Cities",["A real buzz about the place","Urban tales","Urban planning"],
    ["City life · Intensifying adverbs and adjectives · Reinforcing, emphasizing and exemplifying a point","Binomials · Urban myths","Urban plans and policies · Passive structures for plans and predictions"]),
 ("Relationships",["Get the impression","Getting together","Mixed messages"],
    ["Describing people · Giving your impression","Phrasal verbs · Love and long-term relationships","Relationships · Consequences · Would"]),
 ("Culture and identity",["Things are different there"],["Society and culture · Challenging overgeneralizations"]),
 ("Politics","Elections and politics · Alternatives to if · Giving opinions"),
 ("Going out, staying in","Nights out · Describing books · Speculating on what is said"),
 ("Conflict and resolution","Arguments and discussions · War metaphors · Defending and justifying"),
 ("Science and research","Talking about science · Statistics · Expressing surprise and disbelief"),
 ("Nature and nurture","Describing scenery · Animals · Emphatic tags"),
 ("Work","Roles and tasks · Work rights and benefits · Deductions"),
 ("Health and illness","Medical procedures · Actions, processes and the body · Replacing forgotten words"),
 ("Play","Sports and events · Linking words and phrases · Irony and humour"),
 ("History","Personal histories · Historical events · Similes"),
 ("News and the media","Commenting on news stories · Common sayings · Heads and tails"),
 ("Business and economics","The economy and finance · Business situations · Small talk"),
 ("Trends","Style and fashion · Trends · Backtracking and correcting"),
 ("Danger and risk","Accidents and injuries · Laws and regulations · Interjections")]
units=[];nm={};extmap={}
for i,u in enumerate(U,1):
    titles,ds=(u[1],u[2]) if len(u)==3 else ([u[0]],[u[1]])
    ls=[]
    for j,(t,d) in enumerate(zip(titles,ds)):
        n=f"{i}{'ABC'[j]}" if len(u)==3 else str(i)
        pages=OPEN.get(n,[])
        for p,name,f in pages: nm[p]=name;extmap[f"{n}/{p}"]=f
        ls.append(dict(n=n,t=t,d=d,open=bool(pages),tr="all" if pages else None,pages=[p[0] for p in pages],classic=False))
    units.append(dict(u=str(i),t=u[0],ls=ls))

def sub(s,a,b):
    assert a in s,a
    return s.replace(a,b)
s=open(f"{SRC}/index.html",encoding="utf8").read()
i=s.index("const D=");e=s.index("\n",i)
D=json.loads(s[i+8:e].rstrip().rstrip(";"))
D["units"]=units
D["student"]={"name":"Vale","code":CODE}
D["links"]=[["feedback/index.html","📝","Lesson feedback"]]
D["plan"]=None
D.update(nm=nm,extmap=extmap,ext={},done=[],dirs={},demo=None,build=time.strftime("%Y%m%d%H%M"))
D["progress"].update(tasks=[],speech=[],vocabStats=None)
s=s[:i]+"const D="+json.dumps(D,ensure_ascii=False)+";"+s[e:]
s=sub(s,"<title>Tamara · My English</title>","<title>English for Vale · C1</title>")
s=sub(s,"<span>Student</span>","<span>C1 English</span>")
s=sub(s,'Your teacher<b>Valentyna Hordiienko</b>Middle Learning Architect','My course<b>Outcomes Advanced</b>C1 · 3rd edition')
s=sub(s,'''📊</i>My progress</a>''','''📊</i>My progress</a>\n  <a class="nv" href="#course"><i aria-hidden="true">📗</i>My course</a>''')
s=sub(s,'<div id="oldsec" hidden>','<div id="oldsec">')   # all 16 units visible: there is no separate course site here
s=sub(s,"No assignments yet. Your teacher adds them after the lesson.","No assignments yet. They appear here after each lesson.")
s=sub(s,'"<p>Your first lesson will appear here.</p>"','"<h2>English for Vale · C1</h2><p>Outcomes Advanced. Your first lesson will appear here.</p>"')
s=sub(s,"Your teacher hasn\\'t assessed your speaking yet.","No speaking results yet.")
s=sub(s,"^ge b2 .*in class","^ge c1 .*in class")
s=sub(s,"Your teacher will set the next date","No fixed time: study when it suits you")
assert "amara" not in s and "hristmas" not in s, "personal data left"
open(f"{OUT}/index.html","w",encoding="utf8").write(s)

f=open(f"{SRC}/feedback/index.html",encoding="utf8").read()
h=f.index('<div class="card focus">');z=f.index("<footer>")
f=f[:h]+'<div class="card empty">Feedback is coming soon. It appears here after the first lesson.</div>'+f[z:]
f=sub(f,"Choose a day in the calendar. Hover over a blue day to see what we did.","Every finished lesson will have its own page here.")
assert "amara" not in f
os.makedirs(f"{OUT}/feedback",exist_ok=True)
open(f"{OUT}/feedback/index.html","w",encoding="utf8").write(f)
