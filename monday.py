import sys, re, html as H
sys.path.insert(0,'.')
from render import page, P
from emails import NAME, WEEK, QUIZ, OOMW
src=open('/home/claude/hannahorner/notebook/your-week-by-design/index.html').read()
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
 "First Monday letter! Here's the deal: every Monday you get Your Week, By Design. Not a horoscope. What your design means for the week ahead: what to decide, where your time goes and how you'll probably feel.",
 "It's December, so everybody wants a piece of you before the year ends. Here's how to give it on purpose:",
 "RAW:"+"".join(cond),
 f"BTN:Read all five types|{WEEK}",
 "Hanna",
 f"PS:OUT OF MY WAY starts January 1. Forty days of me in your subconscious with you, so 2027 is the year you look back on. <a href=\"{OOMW}\">Have a look</a>."]
open('html/monday_2026-12-07.html','w').write(page({"subject":"Your week, by design 🔮","body":body},"What to decide, where your time goes, how you'll feel."))
print(len(blocks),[b[0] for b in blocks])
