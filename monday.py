import sys, re, html as H
sys.path.insert(0,'.')
from render import page, P
from emails import NAME, WEEK, QUIZ, OOMW
DATE=sys.argv[1] if len(sys.argv)>1 else '2026-12-28'
SITE=sys.argv[2] if len(sys.argv)>2 else '/home/claude/hannahorner'
CLEAR='https://hannahorner.com/clear/'
src=open(SITE+'/notebook/your-week-by-design/index.html').read()
blocks=re.findall(r'<div class="t"[^>]*><h2>(.*?)</h2>(.*?)</div>',src,re.S)
def sec(body):
    b=re.sub(r'<h3>(.*?)</h3>',r'<p style="'+P+r'margin-bottom:4px;"><strong>\1</strong></p>',body)
    return b.replace('<p>',f'<p style="{P}">')
cond=[]
for i,(name,body) in enumerate(blocks):
    kw='if' if i==0 else 'elif'
    cond.append(f'{{% {kw} contact.HD_TYPE == "{name}" %}}<p style="{P}font-size:22px;"><strong>Your week as a {name}</strong></p>{sec(body)}')
allsec="".join(f'<p style="{P}font-size:22px;"><strong>{n}</strong></p>{sec(b)}' for n,b in blocks)
cond.append(f'{{% else %}}<p style="{P}">Don\'t know your type yet? <a href="{QUIZ}">Take the quiz</a> (about three minutes) and next Monday your section goes on top. Here\'s everyone this week:</p>{allsec}{{% endif %}}')
body=[f"Hey {NAME},",
 "It's that weird week where nobody knows what day it is, breakfast is leftover chocolate, and the whole internet wants your 2027 goals by midnight on Thursday.",
 "You don't have to plan your year the way everybody else does. Some of us need sticky notes, some of us need a nap first. Here's how to do it your way, by your design:",
 "RAW:"+"".join(cond),
 f"BTN:Read all five types|{WEEK}",
 "Hanna",
 f"PS:CLEAR 2026, my free live group hypnosis, is TODAY. You lie down, you close your eyes, and we clear out the old year before you write one single goal for 2027. <a href=\"{CLEAR}\">Save your spot</a> (the time's on the page)."]
open(f'monday_{DATE}.html','w').write(page({"subject":"Your week, by design 🔮","body":body},"Before you write one single 2027 goal, read yours."))
print(len(blocks),[b[0] for b in blocks])
