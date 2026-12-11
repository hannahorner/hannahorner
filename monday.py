import sys, re, html as H
sys.path.insert(0,'.')
from render import page, P
from emails import NAME, WEEK, QUIZ, OOMW
DATE=sys.argv[1] if len(sys.argv)>1 else '2026-12-14'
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
 "Last full week before Christmas. You know the one: half your clients go quiet, the other half suddenly want EVERYTHING before Friday, and you're somehow also in charge of the school concert and the gifts.",
 "Here's how to run it your way, by your design:",
 "RAW:"+"".join(cond),
 f"BTN:Read all five types|{WEEK}",
 "Hanna",
 f"PS:CLEAR 2026 is Monday December 28 at noon Mountain. A free live group hypnosis with me, so you leave 2026 where it belongs and walk into 2027 lighter. <a href=\"{CLEAR}\">Save your spot</a>."]
open(f'monday_{DATE}.html','w').write(page({"subject":"Your week, by design 🔮","body":body},"The circle-back-in-January week. Here's yours."))
print(len(blocks),[b[0] for b in blocks])
